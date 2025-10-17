from django.contrib.auth.models import User
from django.db.models import Avg
from django.shortcuts import render, redirect

from projekat.forms import ZaposleniForm
from projekat.models import Zaposleni, Recenzija
from projekat.views.utils import redirect_by_role

def admin(request):
    if not request.user.is_authenticated:
        return redirect('prijava')
    if request.user.zap.tip != 'A':
        return redirect_by_role(request.user)
    return render(request, 'admin/profil.html')

def zaposleni(request):
    if not request.user.is_authenticated:
        return redirect('prijava')
    if request.user.zap.tip != 'A':
        return redirect_by_role(request.user)

    zaposleni = Zaposleni.objects.all()
    zaposleni_lista = []
    for z in zaposleni:
        ocena = '-'
        if z.tip == 'K':
            avg = Recenzija.objects.filter(konobar=z).aggregate(avg_ocena=Avg('ocena'))['avg_ocena']
            if avg is not None:
                ocena = round(avg, 1)

        zaposleni_lista.append({
            'id': z.id,
            'ime': z.user.first_name,
            'prezime': z.user.last_name,
            'email': z.user.email,
            'korisnicko_ime': z.user.username,
            'lozinka': z.user.password,
            'tip': z.tip,
            'ocena': ocena
        })

    return render(request, 'admin/zaposleni.html', {'zaposleni': zaposleni_lista})

def dodaj_zaposlenog(request):
    if not request.user.is_authenticated:
        return redirect('prijava')
    # Samo admin može da dodaje zaposlenog
    if not hasattr(request.user, 'zap') or request.user.zap.tip != 'A':
        return redirect('neki_url_za_redirekciju')

    if request.method == 'POST':
        form = ZaposleniForm(request.POST)
        if form.is_valid():
            # Kreiraj User i Zaposleni objekat
            data = form.cleaned_data
            user = User.objects.create_user(
                username=data['username'],
                first_name=data['first_name'],
                last_name=data['last_name'],
                email=data['email'],
                password=data['password']
            )
            # Zaposleni objekat
            Zaposleni.objects.create(user=user, tip=data['tip'])
            return redirect('pregled_zaposlenih')  # posle čuvanja redirektuje
    else:
        form = ZaposleniForm()  # instanca prazne forme za GET zahtev

    return render(request, 'admin/dodaj_zaposlenog.html', {'form': form})

def artikli(request):
    return render(request)

def dodaj_artikal(request):
    return render(request)

def promeni_cenu(request):
    return render(request)

def tipovi_artikala(request):
    return render(request)

def dodaj_tip_artikla(request):
    return render(request)

def raspored_stolova(request):
    return render(request)

