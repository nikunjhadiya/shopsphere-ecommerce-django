from urllib3 import request
from django.contrib import messages
from django.shortcuts import render, redirect
from .models import Address, OrderItemModel, OrderModel
from .form import AddressForm
from django.shortcuts import get_object_or_404
from cart.models import CartModel

# Create your views here.
def address(request):

    if not request.user.is_authenticated:
        return redirect("login")

    address_data = Address.objects.filter(host=request.user)

    return render(request, "address.html", {
        "address_data": address_data
    })

def add_address(request):

    if not request.user.is_authenticated:
        return redirect("login")

    total_address = Address.objects.filter(host=request.user).count()

    if total_address >= 5:
        messages.error(request, "You can add a maximum of 5 addresses.")
        return redirect("address")

    if request.method == "POST":
        form = AddressForm(request.POST)

        if form.is_valid():
            form_data = form.save(commit=False)
            form_data.host = request.user

            # First address becomes default
            if total_address == 0:
                form_data.is_default = True

            # If user selected Is Default
            elif form.cleaned_data["is_default"]:
                Address.objects.filter(
                    host=request.user,
                    is_default=True
                ).update(is_default=False)

            form_data.save()

            messages.success(request, "Address added successfully.")
            return redirect("address")

    else:
        form = AddressForm()

    return render(request, "add_address.html", {
        "form": form
    })

def update_address(request, pk):

    address_data = get_object_or_404(
        Address,
        id=pk,
        host=request.user
    )

    if request.method == "POST":
        form = AddressForm(request.POST, instance=address_data)

        if form.is_valid():
            address = form.save(commit=False)

            # User checked Is Default
            if form.cleaned_data["is_default"]:

                Address.objects.filter(
                    host=request.user,
                    is_default=True
                ).exclude(id=address.id).update(is_default=False)

            address.save()

            messages.success(request, "Address updated successfully.")
            return redirect("address")

    else:
        form = AddressForm(instance=address_data)

    return render(request, "update_address.html", {
        "form": form
    })
    
def delete_address(request, pk):

    address = get_object_or_404(
        Address,
        id=pk,
        host=request.user
    )

    was_default = address.is_default

    address.delete()

    if was_default:
        new_default = Address.objects.filter(
            host=request.user
        ).first()

        if new_default:
            new_default.is_default = True
            new_default.save()

    return redirect("address")

    
def check_out(request):

    if not request.user.is_authenticated:
        return redirect("login")

    cart_items = CartModel.objects.filter(host=request.user)

    grand_total = 0
    for item in cart_items:
        item.total = item.product.price * item.quantity
        grand_total += item.total

    addresses = Address.objects.filter(host=request.user)

    context = {
        "cart_items": cart_items,
        "addresses": addresses,
        "grand_total": grand_total,
    }

    return render(request, "check_out.html", context)

from django.shortcuts import redirect
from django.contrib import messages

def place_order(request):

    if not request.user.is_authenticated:
        return redirect("login")

    if request.method != "POST":
        return redirect("check_out")

    address_id = request.POST.get("address")

    if not address_id:
        messages.error(request, "Please select an address.")
        return redirect("check_out")

    address = get_object_or_404(
        Address,
        id=address_id,
        host=request.user
    )

    cart_products = CartModel.objects.filter(host=request.user)

    if not cart_products.exists():
        messages.error(request, "Your cart is empty.")
        return redirect("check_out")

    grand_total = 0

    for item in cart_products:
        grand_total += item.product.price * item.quantity

    order = OrderModel.objects.create(
        user=request.user,
        address=address,
        total_amount=grand_total
    )

    for item in cart_products:

        OrderItemModel.objects.create(
            order=order,
            product=item.product,
            price=item.product.price,
            quantity=item.quantity
        )

        item.product.stock -= item.quantity
        item.product.save()

    cart_products.delete()

    messages.success(request, "Order placed successfully!")

    return redirect("orders")

    
def orders(request):

    if not request.user.is_authenticated:
        return redirect("login")

    orders = OrderModel.objects.filter(
        user=request.user
    ).order_by("-created_at")

    return render(request, "orders.html", {
        "orders": orders
    })


