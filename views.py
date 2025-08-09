from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib import messages
from .forms import SignUpForm, LoginForm
from .models import Order
import json

def index(request):
    return render(request, 'index.html')

def menu(request):
    return render(request, 'menu.html')

def order(request):
    if request.method == 'POST':
        items = request.POST.get('items')
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        address = request.POST.get('address')
        order_type = request.POST.get('orderType')
        delivery_time = request.POST.get('deliveryTime')

        order = Order.objects.create(
            user=request.user,
            items=items,
            name=name,
            phone=phone,
            email=email,
            address=address,
            order_type=order_type,
            delivery_time=delivery_time
        )
        order.save()
        return redirect('orders')
    return render(request, 'order.html')

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('/')
    else:
        form = LoginForm()
    return render(request, 'login.html', {'form': form})

def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('/')
    else:
        form = SignUpForm()
    return render(request, 'login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('/')

def orders(request):
    user_orders = Order.objects.filter(user=request.user)
    return render(request, 'orders.html', {'orders': user_orders})

def profile(request):
    return render(request, 'profile.html')

def about(request):
    return render(request, 'about.html')

def blog(request):
    return render(request, 'blog.html')

def brands(request):
    return render(request, 'brands.html')

def cart(request):
    return render(request, 'cart.html')

def events(request):
    return render(request, 'events.html')

def faq(request):
    return render(request, 'faq.html')

def fashion(request):
    return render(request, 'fashion.html')

def privacy(request):
    return render(request, 'privacy.html')

def return_exchange(request):
    return render(request, 'return-exchange.html')

def services(request):
    return render(request, 'services.html')

def support(request):
    return render(request, 'support.html')

def terms(request):
    return render(request, 'terms.html')

def testimonial(request):
    return render(request, 'testimonial.html')