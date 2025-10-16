import secrets
import string

from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.shortcuts import render, redirect

from projekat.views.utils import redirect_by_role


def prijava(request):
    if request.user.is_authenticated:
        return redirect_by_role(request.user)
    error = ''
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(username=username, password=password)
        if user:
            login(request, user)
            return redirect_by_role(request.user)
        error = 'Pogresni kredencijali'
    return render(request, 'prijava/prijava.html', context={'error': error})

def odjava(request):
    if request.user.is_authenticated:
        logout(request)
    return redirect('prijava')

def restauracija(request):
    if request.user.is_authenticated:
        return redirect_by_role(request.user)
    msg = ''
    if request.method == 'POST':
        email = request.POST.get('email')
        try:
            user = User.objects.get(email=email)
            reset_password(user)
            msg = 'Lozinka poslata'
        except:
            msg = 'Nepostojeca email adresa'
            return render(request, 'prijava/restauracija.html', context={'msg': msg, 'success': False})
    return render(request, 'prijava/restauracija.html', context={'msg': msg, 'success': True})

def reset_password(user):
    alphabet = string.ascii_letters + string.digits
    new_password = ''.join(secrets.choice(alphabet) for _ in range(10))

    user.set_password(new_password)
    user.save()

    send_mail(
        subject='Restauracija lozinke',
        message=(
            f'Pozdrav {user.username},\n\n'
            f'Vaša nova lozinka je: {new_password}\n\n'
            f'Želimo Vam ugodan ostatak dana,\n'
            f'BarAssistant tim.'
        ),
        from_email='aleksa.se2003@gmail.com',
        recipient_list=[user.email],
        fail_silently=False,
    )
