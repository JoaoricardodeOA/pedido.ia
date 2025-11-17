from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login

def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        password2 = request.POST.get("password2")
        
        if password != password2:
            return render(request, "sistema/register.html", {"error": "As senhas não coincidem"})
        
        if User.objects.filter(username=username).exists():
            return render(request, "sistema/register.html", {"error": "Usuário já existe"})
        
        user = User.objects.create_user(username=username, password=password)
        login(request, user)
        return redirect("dashboard")
    
    return render(request, "sistema/register.html")
