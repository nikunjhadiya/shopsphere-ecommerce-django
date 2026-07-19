from django.urls import path
from .views import *


urlpatterns = [
    path('',home,name='home'),
    # path('order/',order,name='order'),
    # path('cart/',cart,name='cart'),
    path('address/',address,name='address'),
    path('about/',about,name='about'),
    path('prod_det/<int:id>',prod_det,name='prod_det'),
]