import os

from flask import Blueprint, render_template, flash, redirect, url_for, request
from flask_login import login_user, login_required, login_url, logout_user
from werkzeug.utils import secure_filename

from .import auth
from .forms import LoginForm, SignUpForm, PasswordChangeForm
from .models import Customer
from .import db
from werkzeug.security import generate_password_hash, check_password_hash

auth = Blueprint('auth', __name__)


@auth.route('/sign-up', methods=['GET', 'POST'])
def sign_up():
    form = SignUpForm()

    # This block only runs if the form is submitted and all validators pass
    if form.validate_on_submit():

        # Create a new Customer object with the data from the form
        new_customer = Customer(
            email=form.email.data,
            username=form.username.data,
            password=form.password1.data  # Or form.password2.data, they are the same
        )

        try:
            db.session.add(new_customer)
            db.session.commit()
            flash('Account created successfully! You can now log in.', 'success')

            # You can redirect the user after a successful sign-up
            # from flask import redirect, url_for
            # return redirect(url_for('auth.login'))

        except Exception as e:
            # This handles the case where the email is not unique
            db.session.rollback()  # Rollback the session on error
            print(e)
            flash('Account not created! Email or username may already exist.', 'error')

        # Clear form data after successful submission or an exception
        form.email.data = ''
        form.username.data = ''
        form.password1.data = ''
        form.password2.data = ''

    return render_template('signup.html', form=form)

@auth.route('/login',methods= ['GET','POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        email=form.email.data
        password = form.password.data

        customer = Customer.query.filter_by(email=email).first()

        if customer:
            if customer.verify_password(password=password):
                login_user(customer)
                return redirect('/')
            else:
                flash('Incorrect Email or Password')
        else:
            flash("Account does not exit please Sign Up")

    return render_template('login.html', form=form)

@auth.route('/logout', methods=['GET','POST'])
@login_required
def log_out():
    logout_user()
    return redirect('/')

@auth.route('/profile/<int:customer_id>')
@login_required
def profile(customer_id):
    customer = Customer.query.get(customer_id)
    print('Customer ID:', customer_id)
    return render_template('profile.html',customer=customer)


@auth.route('/change-password/<int:customer_id>', methods=['Get','POST'])
@login_required
def change_password(customer_id):
    form = PasswordChangeForm()
    customer = Customer.query.get(customer_id)
    if form.validate_on_submit():
        current_password = form.current_password.data
        new_password = form.new_password.data
        confirm_new_password = form.confirm_new_password.data

        if customer.verify_password(current_password):
            if new_password == confirm_new_password:
                customer.password = confirm_new_password
                db.session.commit()
                flash('Password Updated Successfully')
                return redirect(f'/profile/{customer.id}')
            else:
                flash('New Password do not match!')
        else:
            flash("Current Password is Incorrect")


    return render_template('change_password.html',form=form)

@auth.route('/about')
def about():
    # You can pass data to the template here if needed (e.g., dynamic content)
    page_title = "About Us"
    company_name = "Your Company Name"
    return render_template('about.html', title=page_title, name=company_name)

@auth.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        message = request.form['message']

        # For now, just print to console (extend this to send email or save to DB)
        print(f"Contact Form Submission:")
        print(f"Name: {name}")
        print(f"Email: {email}")
        print(f"Message: {message}")

        # Flash a success message and redirect
        flash('Thank you for your message! We will get back to you soon.')
        return redirect(url_for('auth.contact'))

    # GET request: Render the form
    return render_template('contact.html')
