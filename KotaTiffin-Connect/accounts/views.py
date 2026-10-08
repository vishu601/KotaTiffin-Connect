from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib import messages
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
# Hamara naya custom form import kiya bhae
from .forms import SimpleStudentRegisterForm

def register_view(request):
    if request.method == 'POST':
        form = SimpleStudentRegisterForm(request.POST)
        if form.is_valid():
            # User create karo aur password set karo
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            
            login(request, user)
            messages.success(request, "Registration successful! Welcome to KotaTiffin. 🍱")
            return redirect('tiffin_dashboard')
        else:
            messages.error(request, "Kuch galti hui bhae, details sahi se check karo.")
    else:
        form = SimpleStudentRegisterForm()
    return render(request, 'accounts/register.html', {'form': form})

# login_view aur logout_view pehle jise hi rahenge, unhein mat badalna!



def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user) # Register hote hi direct login kara do bhae
            messages.success(request, "Registration successful! Welcome to KotaTiffin. 🍱")
            return redirect('tiffin_dashboard')
        else:
            messages.error(request, "Kuch galti hui bhae, details sahi se check karo.")
    else:
        form = UserCreationForm()
    return render(request, 'accounts/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('tiffin_dashboard')
        else:
            messages.error(request, "Galat ID ya Password hai bhai!")
    else:
        form = AuthenticationForm()
    return render(request, 'accounts/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('tiffin_dashboard')