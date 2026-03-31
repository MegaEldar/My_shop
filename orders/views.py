from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from .models import Order, OrderItem
from .forms import OrderCreateForm
from catalog.models import Product
from .cart import Cart

# --- БЛОК КОРЗИНЫ ---
@require_POST
def cart_add(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.add(product=product)
    return redirect('orders:cart_detail')

def cart_remove(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    return redirect('orders:cart_detail')

def cart_detail(request):
    cart = Cart(request)
    return render(request, 'orders/cart_detail.html', {'cart': cart})

# --- БЛОК ЗАКАЗОВ ---
def order_create(request):
    cart = Cart(request)
    if len(cart) == 0:
        return redirect('catalog:home') # Нельзя оформить пустую корзину

    if request.method == 'POST':
        form = OrderCreateForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            if request.user.is_authenticated:
                order.user = request.user
            order.save()

            # САМОЕ ВАЖНОЕ: Переносим товары из сессии в базу данных (OrderItem)
            for item in cart:
                OrderItem.objects.create(
                    order=order,
                    product=item['product'],
                    price=item['price'],
                    quantity=item['quantity']
                )
                # Уменьшаем остатки товара на складе (stock)
                product = item['product']
                if product.stock >= item['quantity']:
                    product.stock -= item['quantity']
                    product.save()

            # Очищаем корзину
            cart.clear()
            return render(request, 'orders/created.html', {'order': order})
    else:
        form = OrderCreateForm()
    return render(request, 'orders/create.html', {'cart': cart, 'form': form})

@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user).order_by('-id') 
    return render(request, 'orders/my_orders.html', {'orders': orders})