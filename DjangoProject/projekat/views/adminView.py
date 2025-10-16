from django.shortcuts import render, redirect

from projekat.views.utils import redirect_by_role

def admin(request):
    if not request.user.is_authenticated:
        return redirect('prijava')
    if request.user.zap.tip != 'A':
        return redirect_by_role(request.user)
    return render(request, 'admin/template.html')

def zaposleni(request):
    return render(request)

def dodaj_zaposlenog(request):
    return render(request)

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

