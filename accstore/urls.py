from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('shop/', views.shop, name='shop'),
    path('product/earring/', views.product_earring, name='product-earring'),
    path('product/watch/', views.product_watch, name='product-watch'),
    path('product/bracelet/', views.product_bracelet, name='product-bracelet'),
    path('cart/', views.cart, name='cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('about/', views.about, name='about'),
    path('add-to-cart/', views.add_to_cart, name='add_to_cart'),
    path('remove-from-cart/', views.remove_from_cart, name='remove_from_cart'),
    path('place-order/', views.place_order, name='place_order'),
    path('order-success/', views.order_success, name='order_success'),
    path('buy-now/', views.buy_now, name='buy_now'),
    path('submit-contact/', views.submit_contact, name='submit_contact'),
]
