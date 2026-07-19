
from django.contrib import admin
from .models import Address, OrderModel, OrderItemModel

# Register your models here.

@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "host",
        "full_name",
        "phone_no",
        "city",
        "state",
        "pin_code",
        "is_default",
        "created_at",
    )
    list_filter = ("is_default", "city", "state")
    search_fields = ("full_name", "phone_no", "email", "city", "state")


@admin.register(OrderModel)
class OrderModelAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "user",
        "total_amount",
        "status",
        "created_at",
    )
    list_filter = ("status", "created_at")
    search_fields = ("user__username",)


@admin.register(OrderItemModel)
class OrderItemModelAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "order",
        "product",
        "price",
        "quantity",
    )
    search_fields = (
        "order__id",
        "product__pname",
    )