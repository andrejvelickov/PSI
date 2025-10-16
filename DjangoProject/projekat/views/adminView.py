from django.shortcuts import render


def admin(request):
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

