from django.shortcuts import render
from .models import Order, OrderItem, Book

def home_view(request):
    orders = Order.objects.prefetch_related('items').all()
    context = {'orders': orders}
    return render(request, 'orders_app/home.html', context)