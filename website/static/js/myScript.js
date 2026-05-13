
    // --- Plus Cart ---
    $('.plus-cart').click(function() {
        console.log('Button Clicked');

    var id = $(this).attr('pid').toString();
   // var quantity = $(this).closest('.cart-item').find('.quantity')[0];
    var quantity = this.parentNode.children[2];

    $.ajax({
        type: 'GET',
        url: '/pluscart',
        data: {
            cart_id: id
        },
        success: function(data) {
            console.log(data);

            // ✅ Now data is available here
            quantity.innerText = data.quantity;
            document.getElementById(`quantity${id}`).innerText = data.quantity;
            document.getElementById('amount_tt').innerText = data.amount;
            document.getElementById('totalamount').innerText = data.total;
            document.getElementById('shipping').innerText = `${data.shipping} Ks`;
        }
    });
});
 

    // --- Minus Cart ---
    $('.minus-cart').click(function() {
        const cartId = $(this).attr('pid');
        const quantityEl = $(this).siblings('.quantity');
        const itemToRemove = $(this).closest('.cart-item');

        $.ajax({
            type: 'GET',
            url: '/minuscart',
            data: { cart_id: cartId },
            success: function(data) {
                if (data.error) {
                    alert(data.error);
                    return;
                }

                // If the quantity becomes 0, remove the element from the page
                if (data.quantity === 0) {
                    itemToRemove.remove();
                } else {
                    quantityEl.text(data.quantity);
                    $(`#quantity${cartId}`).text(data.quantity);
                }
                
                updateTotals(data);
            },
            error: function(xhr) {
                alert('An error occurred while removing from cart.');
            }
        });
    });

    // --- Remove Cart ---
$('.remove-cart').click(function(){
    var id = $(this).attr('pid').toString()

    var to_remove = this.parentNode.parentNode.parentNode.parentNode

    $.ajax({
        type: 'GET',
        url: '/removecart',
        data:{
            cart_id: id
        },
        
        success: function(data){
            document.getElementById('amount_tt').innerText = data.amount
            document.getElementById('totalamount').innerText = data.total 
            to_remove.remove()
        }
    })


})