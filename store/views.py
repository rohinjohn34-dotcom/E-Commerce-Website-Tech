from django.shortcuts import get_object_or_404
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Q

from .models import Product

def home(request):
    products = Product.objects.all()

    return render(request, 'store/home.html', {
        'products': products
    })

def login_page(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password')

    return render(request, 'store/login.html')


def register_page(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
        else:
            User.objects.create_user(
                username=username,
                password=password
            )
            messages.success(request, 'Account created! Please login.')
            return redirect('login')

    return render(request, 'store/register.html')


def logout_page(request):
    logout(request)
    return redirect('login')

def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    related_products = Product.objects.filter(
        category=product.category
    ).exclude(id=product.id)

    return render(request, 'store/detail.html', {
        'product': product,
        'related_products': related_products
    })
def category_products(request, category_name):
    products = Product.objects.filter(category=category_name)

    return render(request, 'store/category.html', {
        'products': products,
        'category_name': category_name
    })    
def search_products(request):
    query = request.GET.get('q', '')

    products = Product.objects.filter(
        Q(name__icontains=query) |
        Q(category__icontains=query) |
        Q(brand__icontains=query)
    ) if query else Product.objects.none()

    return render(request, 'store/search.html', {
        'products': products,
        'query': query
    })    
    