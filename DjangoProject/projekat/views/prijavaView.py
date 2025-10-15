from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.shortcuts import render, redirect


def prijava(request):
    if request.user.is_authenticated:
        return rediect_by_role(request.user)
    error = ''
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(username=username, password=password)
        if user:
            login(request, user)
            return rediect_by_role(request.user)
        error = 'Pogresni kredencijali'
    return render(request, 'prijava/prijava.html', context={'error': error})

def odjava(request):
    if not request.user.is_authenticated:
        return redirect('prijava')
    logout(request)
    return redirect('prijava')

def restauracija(request):
    if request.user.is_authenticated:
        return rediect_by_role(request.user)
    msg = ''
    if request.method == 'POST':
        email = request.POST.get('email')
        try:
            User.objects.get(email=email)
        except:
            msg = 'Nepostojeca email adresa'
            return render(request, 'prijava/restauracija.html', context={'msg': msg, 'success': False})
        msg = 'Lozinka poslata'
    return render(request, 'prijava/restauracija.html', context={'msg': msg, 'success': True})

def rediect_by_role(user):
    if user.zaposleni.tip == 'K':
        nexturl = 'konobar'
    elif user.zaposleni.tip == 'M':
        nexturl = 'menadzer'
    else:
        nexturl = 'admin'
    return redirect(nexturl)