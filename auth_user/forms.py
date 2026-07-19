from django.contrib.auth.forms import (UserCreationForm,AuthenticationForm,PasswordResetForm)
from django.contrib.auth.models import User
from django import forms
from .models import userImage


class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = [
            'first_name',
            'last_name',
            'email',
            'username',
            'password1',
            'password2'
        ]


class LoginForm(AuthenticationForm):
    pass


class forgot_password(PasswordResetForm):
    pass


class ImageUploadForm(forms.ModelForm):
    class Meta:
        model = userImage
        fields = ['image']