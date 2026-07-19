from django.shortcuts import render, redirect
from product.models import ProductModel
from .models import CartModel
from django.shortcuts import get_object_or_404

def add_to_cart(request, id):

    if not request.user.is_authenticated:
        return redirect("login")
    product = ProductModel.objects.get(id=id)
    cart = CartModel.objects.filter(
        host=request.user,
        product=product
    ).first()

    if cart:
        cart.quantity += 1
        cart.save()
    else:
        CartModel.objects.create(
            host=request.user,
            product=product,
            quantity=1
        )
    return redirect("home")

def cart(request):
    if not request.user.is_authenticated:
        return redirect("login")

    cart_items = CartModel.objects.filter(host=request.user)
    grand_total = 0
    for item in cart_items:
        item.total = item.product.price * item.quantity
        grand_total += item.total

    return render(request, "cart_items.html", {
        "cart_items": cart_items,
        "grand_total": grand_total
    })

def increase_quantity(request, id):
    cart = CartModel.objects.get(id=id, host=request.user)
    cart.quantity += 1
    cart.save()
    return redirect("cart")

def decrease_quantity(request, id):
    cart = CartModel.objects.get(id=id, host=request.user)
    if cart.quantity > 1:
        cart.quantity -= 1
        cart.save()
    else:
        cart.delete()
    return redirect("cart")

def remove_item(request, id):
    cart = get_object_or_404(CartModel,id=id,host=request.user)
    cart.delete()
    return redirect("cart")

def buy_now(request, id):
    return redirect("cart")