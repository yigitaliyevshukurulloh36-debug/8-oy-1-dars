from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib import messages

from .forms import RegisterForm, LoginForm


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(data=request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Akkaunt muvaffaqiyatli ochildi !!!")
            return redirect('home')
    else:
        form = RegisterForm()
    context = {
        'form': form,
    }
    return render(request, 'registration/register.html', context)

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Assalomu alekum {user.username} Xush kelibsiz !!!")
            return redirect('login')
    else:
        form = LoginForm()
    context = {
        'form': form,
    }
    return render(request, 'registration/login.html', context)


@login_required(login_url='login')
def logaut_view(request):
    logout(request)
    messages.success(request, "Siz accountdan chiqdingiz !!!")
    return redirect('login')