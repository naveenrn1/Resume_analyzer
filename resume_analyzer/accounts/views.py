from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

# Create your views here.


def signup_view(request):
    if request.method=='POST':
        username = request.POST['username']
        password = request.POST['password']

        if User.objects.filter(username = username).exists():
            return render(request, 'accounts/siginup.html', {
                'error':'User name already exists'
            })

        User.objects.create_user(username=username, password=password)
        return redirect('/accounts/login/')
    return render(request, 'accounts/signup.html')

def login_view(request):
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']

        user=authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('/')
        else:
            return render(request, "accounts/login.html",{
                "error":"Invalid user name or password"
            })
    return render(request, 'accounts/login.html')

@login_required 
def dashboard(request):
    return render(request, 'accounts/dashboard.html')

def logout_view(request):
    logout(request)
    return redirect('/accounts/login/')