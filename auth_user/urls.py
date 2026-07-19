from django.urls import path
from .views import *
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('register/',register,name='register'),
    path('',login_,name='login'),
    path('profile/',profile,name='profile'),
    path('logout/',logout_, name='logout'),
    path('update_profile/',update_profile,name='update_profile'),

    # forgot password
    path('forgot_pass/',forgot_pass,name='forgot_pass'),

    path(
    'reset/<uidb64>/<token>/',
    auth_views.PasswordResetConfirmView.as_view(template_name='password_reset_confirm.html'),
    name='password_reset_confirm'), 

    path(
        'reset/<uidb64>/<token>/',
        auth_views.PasswordResetConfirmView.as_view(template_name='password_reset_confirm.html'),
        name='password_reset_confirm'
    ),

    path(
        'reset/complete/',
        auth_views.PasswordResetCompleteView.as_view(template_name='password_reset_complete.html'),
        name='password_reset_complete'
    ),
]