from django.shortcuts import get_object_or_404, redirect, render
from main.models import Product
from .servise import add_to_cart, get_cart
from .models import CartItem


def add_to_cart_view(request, slug):
    product = get_object_or_404(Product, slug=slug)
    add_to_cart(request, product)
    return redirect('views_cart')


def views_cart(request):
    cart = get_cart(request)
    products = CartItem.objects.filter(cart=cart)

    total = sum(
        item.product.price * item.quantity
        for item in products
    )

    print("TOTAL:", total)
    print("PRODUCTS:", products.count())

    return render(request, 'cart.html', {
        'products': products,
        'total': total,
    })


def remove_from_cart_view(request, item_id):

    cart = get_cart(request)

    item = get_object_or_404(

        CartItem,

        id=item_id,

        cart=cart

    )

    item.delete()

    return redirect('views_cart')