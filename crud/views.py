from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from .models import CustomUser


def register(request):
    if request.method == "POST":
        CustomUser.objects.create_user(
            username=request.POST.get('username'),
            email=request.POST.get('email'),
            password=request.POST.get('password'),
            role='student'
        )
        return redirect('login')

    return render(request, 'register.html')


def login_view(request):
    if request.method == "POST":
        user = authenticate(
            request,
            username=request.POST.get('username'),
            password=request.POST.get('password')
        )

        if user:
            auth_login(request, user)
            return redirect('home')

        return render(request, 'login.html', {
            'error': 'Username yoki password noto‘g‘ri'
        })

    return render(request, 'login.html')


def logout_view(request):
    auth_logout(request)
    return redirect('login')


def home(request):
    return render(request, 'home.html')


