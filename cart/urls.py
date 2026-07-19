from django.urls import path
from .views import *

urlpatterns = [
    path("", cart, name="cart"),
    path('add_to_cart/<int:id>',add_to_cart,name='add_to_cart'),
    path("buy/<int:id>/", buy_now, name="buy_now"),
    path("increase/<int:id>/", increase_quantity, name="increase_quantity"),
    path("decrease/<int:id>/", decrease_quantity, name="decrease_quantity"),
    path("remove/<int:id>/", remove_item, name="remove_item"),
]