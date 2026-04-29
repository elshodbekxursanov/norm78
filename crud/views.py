from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .models import Profile


def register(request):
    if request.method == "POST":
        username = request.POST.get('username')

        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {
                'error': 'Bu username allaqachon mavjud!'
            })

        user = User.objects.create_user(
            username=username,
            email=request.POST.get('email'),
            password=request.POST.get('password')
        )

        return redirect('login')

    return render(request, 'register.html')
def login_view(request):
    if request.method == 'POST':
        user = authenticate(
            username=request.POST.get('username'),
            password=request.POST.get('password')
        )

        if user:
            auth_login(request, user)
            return redirect('profile')

    return render(request, 'login.html')


@login_required(login_url='login')
def profile_view(request):
    profile, created = Profile.objects.get_or_create(user=request.user)

    return render(request, 'profile.html', {'profile': profile})

def logout_view(request):
    auth_logout(request)
    return redirect('login')


def home(request):
    return render(request, 'home.html')