from csv import excel
from itertools import product

from flask import Blueprint, render_template, flash, redirect, request, jsonify
from flask_login import login_required, current_user
from sqlalchemy.testing.util import total_size
from twisted.python.compat import items
from .models import Product, Cart, Order
from . import db
from intasend import APIService
views = Blueprint('views', __name__)


API_PUBLISHABLE_KEY = 'ISPubKey_test_358ccdf4-f5c2-4527-95de-bd61214fd400'
API_TOKEN = 'ISSecretKey_test_e8882fd6-e74d-48fe-affe-a3d7fc62c922'

@views.route('/')
def home():
    items = Product.query.filter_by(flash_sale = True)
    return render_template('home.html',items=items,cart=Cart.query.filter_by(customer_link = current_user.id).all()
                           if current_user.is_authenticated else[])



@views.route('/add-to-cart/<int:item_id>')
@login_required
def add_to_cart(item_id):
    item_to_add = Product.query.get(item_id)
    if not item_to_add:
        flash('Product not found')
        return redirect(request.referrer)

    cart_item = Cart.query.filter_by(product_link=item_id, customer_link=current_user.id).first()

    if cart_item:
        try:
            cart_item.quantity += 1
            db.session.commit()
            flash(f'Quantity of {cart_item.product.product_name} has been updated')
        except Exception as e:
            print('Quantity not updated:', e)
            flash(f'Quantity of {cart_item.product.product_name} not updated')
    else:
        new_cart_item = Cart(
            quantity=1,
            product_link=item_to_add.id,
            customer_link=current_user.id
        )
        try:
            db.session.add(new_cart_item)
            db.session.commit()
            flash(f'{new_cart_item.product.product_name} added to cart')
        except Exception as e:
            print('Item not added to cart:', e)
            flash(f'{item_to_add.product_name} has not been added to cart')

    return redirect(request.referrer)


@views.route('/cart')
@login_required
def show_cart():
    cart = Cart.query.filter_by(customer_link= current_user.id) .all()
    amount = 0
    for item in cart:
        amount += item.product.product_price * item.quantity

    return render_template('cart.html',cart=cart,amount=amount,total=amount+3500)


def get_cart_data():
    """Calculates and returns cart-related data for the current user."""
    cart_items = Cart.query.filter_by(customer_link=current_user.id).all()
    amount = sum(item.product.product_price * item.quantity for item in cart_items)
    shipping = 3500
    total = amount + shipping
    return {
        'amount': amount,
        'shipping': shipping,
        'total': total
    }

@views.route('/pluscart')
@login_required
def plus_cart():
    if request.method == 'GET':
        cart_id = request.args.get('cart_id')

        # Validate cart_id
        if not cart_id:
            return jsonify({'error': 'Missing cart_id'}), 400

        cart_item = Cart.query.get(cart_id)

        # Check if item exists and belongs to current user
        if not cart_item or cart_item.customer_link != current_user.id:
            return jsonify({'error': 'Cart item not found or unauthorized'}), 404

        # Increment quantity
        cart_item.quantity += 1
        db.session.commit()

        # Recalculate totals
        cart = Cart.query.filter_by(customer_link=current_user.id).all()
        amount = sum(item.product.product_price * item.quantity for item in cart)

        return jsonify({
            'quantity': cart_item.quantity,
            'amount': amount,
            'shipping': 3500,
            'total': amount + 3500
        })


@views.route('/minuscart', methods=['GET'])
@login_required
def minus_cart():
    cart_id = request.args.get('cart_id')
    cart_item = Cart.query.get(cart_id)

    if not cart_item:
        return jsonify({'error': 'Cart item not found.'}), 404

    # Decrease quantity and commit if it's greater than 1
    if cart_item.quantity > 1:
        cart_item.quantity -= 1
        db.session.commit()
        data = get_cart_data()
        data['quantity'] = cart_item.quantity
    else:
        # If quantity is 1, delete the item
        db.session.delete(cart_item)
        db.session.commit()
        data = get_cart_data()
        data['quantity'] = 0  # Indicates to the frontend that the item is gone

    return jsonify(data)


@views.route('/removecart', methods=['GET'])
@login_required
def remove_cart():
    cart_id = request.args.get('cart_id')
    cart_item = Cart.query.get(cart_id)

    if not cart_item:
        # Already removed, nothing to do
        return jsonify(get_cart_data())

    db.session.delete(cart_item)
    db.session.commit()

    data = get_cart_data()
    data['quantity'] = 0

    return jsonify(data)


@views.route('/place-order')
@login_required
def place_order():
    customer_cart = Cart.query.filter_by(customer_link=current_user.id).all()

    if not customer_cart:
        flash('Your cart is Empty')
        return redirect('/')

    try:
        # Step 1: Calculate total
        total = sum(item.product.product_price * item.quantity for item in customer_cart)

        # Step 2: Call API once
        service = APIService(token=API_TOKEN, publishable_key=API_PUBLISHABLE_KEY, test=True)
        create_order_response = service.collect.mpesa_stk_push(
            phone_number=current_user.phone_number if hasattr(current_user, 'phone_number') else 254708374149,
            email=current_user.email if hasattr(current_user, 'email') else None,
            amount=total + 3500,  # include shipping/fee
            narrative='Purchase of goods'
        )

        # Step 3: Save each order
        for item in customer_cart:
            new_order = Order(
                quantity=item.quantity,
                price=item.product.product_price,
                status=create_order_response.get('invoice', {}).get('state', 'Pending').capitalize(),
                payment_id=create_order_response.get('id'),
                product_link=item.product_link,
                customer_link=item.customer_link
            )
            db.session.add(new_order)

            # Update stock
            product = Product.query.get(item.product_link)
            if product:
                product.in_stock -= item.quantity

            # Clear item from cart
            db.session.delete(item)

        # Commit once
        db.session.commit()

        flash('Order Placed Successfully')
        return redirect('/orders')

    except Exception as e:
        db.session.rollback()  # rollback if error
        print(f"Error placing order: {e}")
        flash('Order not placed')
        return redirect('/orders')



@views.route('/orders')
@login_required
def order():
    orders = Order.query.filter_by(customer_link=current_user.id).all()
    return render_template('order.html', orders=orders)


@views.route('/search',methods=['GET','POST'])
def search():
    if request.method =='POST':
        search_query = request.form.get('search')
        items = Product.query.filter(Product.product_name.ilike(f'%{search_query}%')).all()
        return render_template('search.html',items=items,cart=Cart.query.filter_by(customer_link=current_user.id).all()
                               if current_user.is_authenticated else[])

    return render_template('search.html')

