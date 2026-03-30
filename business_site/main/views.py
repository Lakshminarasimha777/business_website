from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from django.contrib import messages
from .forms import RegisterForm, ContactForm
from .models import Contact, Service

def register(request):
    form = RegisterForm()

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            messages.success(request, 'Registration successful. Please log in.')
            return redirect('login')

    return render(request, 'register.html', {'form': form})


def login_view(request):
    form = AuthenticationForm()

    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')

    if request.user.is_authenticated:
        return redirect('dashboard')

    return render(request, 'login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('/')

def home(request):
    services = Service.objects.all()[:3]
    return render(request, 'home.html', {'services': services})

def services(request):
    services = Service.objects.all()
    return render(request, 'services.html', {'services': services})

@login_required
def dashboard(request):
    services = Service.objects.all()
    recent_messages = Contact.objects.order_by('-id')[:5]
    return render(request, 'dashboard.html', {
        'services': services,
        'recent_messages': recent_messages,
        'total_users': User.objects.count(),
        'total_services': services.count(),
        'total_messages': Contact.objects.count(),
    })

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thank you! Your message has been sent.')
            return redirect('contact')
    else:
        form = ContactForm()

    return render(request, 'contact.html', {'form': form})


def about(request):
    return render(request, 'about.html')    