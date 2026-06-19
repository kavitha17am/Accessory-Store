from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt
from django.contrib import messages
from django.core.mail import send_mail  # optional if sending email
from django.conf import settings
from .models import ContactMessage

def index(request):
    return render(request, 'index.html')

def shop(request):
    return render(request, 'shop.html')

def product_earring(request):
    return render(request, 'product-earring.html')

def product_watch(request):
    return render(request, 'product-watch.html')

def product_bracelet(request):
    return render(request, 'product-bracelet.html')

def cart(request):
    return render(request, 'cart.html')

def checkout(request):
    return render(request, 'checkout.html')

def about(request):
    return render(request, 'about.html')

def add_to_cart(request):
    if request.method == 'POST':
        name = request.POST.get('product_name')
        price = request.POST.get('product_price')
        cart = request.session.get('cart', [])

        # Ensure cart is a list
        if not isinstance(cart, list):
            cart = []

        cart.append({'name': name, 'price': price})
        request.session['cart'] = cart
        return redirect('cart')
    return redirect('shop')

def remove_from_cart(request):
    if request.method == 'POST':
        name = request.POST.get('product_name')
        cart = request.session.get('cart', [])

        # Ensure cart is a list
        if isinstance(cart, list):
            cart = [item for item in cart if item.get('name') != name]

        request.session['cart'] = cart
        return redirect('cart')
    return redirect('cart')

def place_order(request):
    if request.method == 'POST':
        if 'cart' in request.session:
            del request.session['cart']
        messages.success(request, "Your order has been placed successfully!")
        return redirect('order_success')
    return redirect('checkout')

def order_success(request):
    return render(request, 'order_success.html')

@csrf_exempt
def buy_now(request):
    if request.method == "POST":
        product_name = request.POST.get("product_name")
        product_price = request.POST.get("product_price")

        # Set the cart to contain only one item (Buy Now)
        cart = [{'name': product_name, 'price': product_price}]
        request.session['cart'] = cart

        return redirect("checkout")

    return redirect("shop")

def submit_contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        ContactMessage.objects.create(name=name, email=email, message=message)

        messages.success(request, "Message sent successfully!",extra_tags='contact')
        return redirect('about')  # Or wherever you want to redirect

    return redirect('about')
