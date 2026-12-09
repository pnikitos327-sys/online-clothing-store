from django.shortcuts import render, get_object_or_404
from .models import Product, Category
import random

def main(request):
    products = Product.objects.all()

    return render(request, 'main.html', {
        'products': products,
        'random_products': get_random_products()
    })

def card(request, slug):
    product = get_object_or_404(Product, slug=slug)
    main_image = product.images.filter(is_main=True).first()

    return render(request, 'card.html', {
        'product': product,
        'main_image': main_image,
        'random_products': get_random_products()
    })

def category(request, slug):
    category = get_object_or_404(Category, slug=slug)
    products = Product.objects.filter(category=category)

    return render(request, 'category.html', {
        'category': category,
        'products': products,
        'random_products': get_random_products()
    })

def product_ls2(request):
    products = list(Product.objects.all())
    random_products = random.sample(products, min(4, len(products)))

    return render(request, 'layout.html', {
        'random_products': random_products
    })

def get_random_products():
    products = list(Product.objects.all())
    return random.sample(products, min(4, len(products)))