from django.shortcuts import redirect, render
from .models import Cart
from products.models import Product


def add_to_cart(request, product_id):

    product = Product.objects.get(id=product_id)

    cart_item = Cart.objects.filter(
        user=request.user,
        product=product
    ).first()

    if cart_item:
        cart_item.quantity += 1
        cart_item.save()

    else:
        Cart.objects.create(
            user=request.user,
            product=product,
            quantity=1
        )

    return redirect('cart_view')


def cart_view(request):

    cart_items = Cart.objects.filter(user=request.user)

    return render(request, 'cart/cart.html', {
        'cart_items': cart_items
    })