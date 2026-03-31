from django.urls import path
from . import views

app_name = 'orders'

urlpatterns = [
    # Пути корзины
    path('cart/', views.cart_detail, name='cart_detail'),
    path('cart/add/<int:product_id>/', views.cart_add, name='cart_add'),
    path('cart/remove/<int:product_id>/', views.cart_remove, name='cart_remove'),
    
    # Пути заказов
    path('create/', views.order_create, name='order_create'),
    path('my-orders/', views.my_orders, name='my_orders'),
]