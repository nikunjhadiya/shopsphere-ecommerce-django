from django.shortcuts import render,redirect
from .forms import RegisterForm,LoginForm,ImageUploadForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login,logout

# to upload profile image
from django.contrib.auth.forms import PasswordResetForm
from .models import userImage

from django.contrib.auth.models import User



def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Registered Successfully')
            return redirect('login')
    else:
        form = RegisterForm() 
    return render(request, 'register.html', {'form': form}) 


def login_(request):
    if request.method == 'POST': 
        form = LoginForm(request=request,data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request,user)
            # messages.success(request,'Login successful!!')
            return redirect('home')
        else:
            messages.error(request,'username or password incorrect!')
            return redirect('login')
    else:
        form = LoginForm()
    return render(request,'login.html',{'form':form})


def logout_(request):
    logout(request) 
    return redirect('login')


def forgot_pass(request):
    if request.method == 'POST':
        form = PasswordResetForm(request.POST)
        if form.is_valid():
            form.save(request=request)
            messages.success(request,'Password reset link sent!')
            # return redirect('password_reset_confirm')
        else:
            messages.error(request,'Email not found!')
    else:
        form = PasswordResetForm()

    return render(request,'forgot_pass.html',{'form': form})



@login_required(login_url='login_')
def profile(request):  
    profile_pic = userImage.objects.filter(host=request.user).first()
    if request.method == 'POST':
        form = ImageUploadForm(request.POST, request.FILES)
        if form.is_valid():
            # Agar pehle se pic hai to update karo, nahi hai to naya banao
            if profile_pic:
                profile_pic.image = form.cleaned_data['image']
                profile_pic.save()
            else:
                obj = form.save(commit=False) 
                obj.host = request.user
                obj.save()
            messages.success(request, 'Profile picture updated!')
            return redirect('profile')
    else:
        form = ImageUploadForm()

    return render(request, 'profile.html', {
        'form': form,
        'profile_pic': profile_pic 
    })

from django.contrib import messages
from django.shortcuts import render, redirect

def update_profile(request):
    user = request.user

    if request.method == 'POST':
        user.first_name = request.POST['fname']
        user.last_name = request.POST['lname']
        user.email = request.POST['email']

        user.save()

        messages.success(request, 'Profile updated successfully!')
        return redirect('profile')

    return render(request, 'update_profile.html', {'user': user})


