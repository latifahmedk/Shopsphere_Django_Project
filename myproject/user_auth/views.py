from django.shortcuts import redirect, render
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from base.views import *

def login_(request):

    if request.method == 'POST':
        username=request.POST['username']
        password=request.POST['password']
        u=authenticate(username=username,password=password)
        if u:
            login(request,u)
            return redirect('home')

        # logic for wrong credentials
       

    return render(request,'login_.html',{'login_':True})

def register(request):
    if request.method == 'POST':
        first_name=request.POST['first_name']
        last_name=request.POST['last_name']
        email=request.POST['email']
        username=request.POST['username']
        password=request.POST['password']
        comfirm_password=request.POST['confirm_password']
        # logic for confirm pass,
        # integrity,
        #  password length min 8char max16 and mixchar
        u=User.objects.create(
            first_name=first_name,
            last_name=last_name,
            email=email,
            username=username
        )
        u.set_password(password)
        u.save()
        return redirect('login_')
    return render(request,'register.html',{'login_':True})


def logout_(request):
    logout(request)
    return redirect('login_')

def profile(request):

    # write logic for update profile and reset password

    return render(request,'profile.html',{'profile':True,'cart_count':cart_count(request)})


