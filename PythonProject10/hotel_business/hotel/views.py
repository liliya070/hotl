# hotel/views.py

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import Service

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('services_list')
        else:
            messages.error(request, "Invalid username or password.")
    return render(request, 'hotel/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

def services_list(request):
    services = Service.objects.all()
    return render(request, 'hotel/services_list.html', {'services': services})