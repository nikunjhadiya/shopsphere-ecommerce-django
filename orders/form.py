from django import forms
from .models import Address

class AddressForm(forms.ModelForm):
    class Meta:
        model = Address
        fields = "__all__"
        exclude = ("host",)

        labels = {
            "is_default": "Set as default address",
        }