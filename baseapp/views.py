from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from .models import Booktable

def home(request):
    return render(request,"index1.html")

def about(request):
    return render(request,"about1.html")

def menu(request):
    return render(request,"menu1.html")

def contact(request):
    return render(request,"contact1.html")

def booktable(request):
    @login_required(login_url='login')
    def book_table(request):
        if request.method == "POST":
            Booktable.objects.create(
            user=request.user,
            name=request.POST['name'],
            phone=request.POST['phone'],
            date=request.POST['date'],
            time=request.POST['time'],
            guests=request.POST['guests'],
        )

        messages.success(
            request,
            "✅ Booking submitted successfully. Waiting for admin approval."
        )
    return render(request,"booktable.html")

def signup(request):
     if request.method == "POST":
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('signup')

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(request, "Account created successfully. Please sign in.")
           

     return render(request,"signup.html")

def signin(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('book_table')   

        else:
            messages.error(request, "Invalid login credentials")
            return redirect('login')
    return render(request,"signin.html")