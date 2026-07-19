from django.contrib import admin
from django.utils.html import format_html
from .models import CategoryModel, ProductModel


@admin.register(CategoryModel)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("cname", "category_image", "is_delete", "created_at")

    list_filter = ("is_delete", "created_at")

    search_fields = ("cname",)

    list_editable = ("is_delete",)

    ordering = ("-created_at",)

    def category_image(self, obj):
        if obj.cimage:
            return format_html(
                '<img src="{}" width="50" height="50" style="border-radius:5px;" />',
                obj.cimage.url
            )
        return "No Image"

    category_image.short_description = "Image"


@admin.register(ProductModel)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        "pname",
        "category",
        "price",
        "stock",
        "is_available",
        "product_image",
        "is_delete",
        "created_at",
    )

    list_filter = (
        "category",
        "is_available",
        "is_delete",
        "created_at",
    )

    search_fields = (
        "pname",
        "pdesc",
        "category__cname",
    )

    list_editable = (
        "price",
        "stock",
        "is_available",
        "is_delete",
    )

    ordering = ("-created_at",)

    list_per_page = 20

    def product_image(self, obj):
        if obj.pimage:
            return format_html(
                '<img src="{}" width="50" height="50" style="border-radius:5px;" />',
                obj.pimage.url
            )
        return "No Image"

    product_image.short_description = "Image"