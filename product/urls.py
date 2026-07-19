from django.urls import path
from .views import cart, address, orders

urlpatterns = [
    path("cart/", cart, name="cart"),
    path("address/", address, name="address"),
    path("orders/", orders, name="orders"),
]
