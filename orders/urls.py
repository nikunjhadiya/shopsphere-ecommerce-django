from django.urls import path
from .views import *
urlpatterns = [
    path("", address, name="address"),
    path("add/", add_address, name="add_address"),
    path("update/<int:pk>/", update_address, name="update_address"),
    path("delete/<int:pk>/", delete_address, name="delete_address"),
    path("checkout/", check_out, name="check_out"),
    path("place-order/", place_order, name="place_order"),
    path("orders/",orders, name="orders"),
]