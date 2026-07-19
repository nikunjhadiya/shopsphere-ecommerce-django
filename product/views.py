from django.shortcuts import render
from .models import CategoryModel, ProductModel

# Create your views here.


def cart(request):
    return render(request, "cart.html")

def address(request):
    return render(request, "address.html")

def orders(request):
    return render(request, "orders.html")