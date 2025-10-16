from django.shortcuts import render

from projekat.models import Artikal


def pocetna(request):
    return render(request, 'gost/pocetna.html', {'ime': 'Restoran Franš'})

def karta_pica(request):
    #artikli = Artikal.objects.all()
    artikli = [
        {'naziv': 'Espreso', 'cena': 200, 'velicina_serviranja': '60 ml'},
        {'naziv': 'Zaječarsko pivo', 'cena': 250, 'velicina_serviranja': '0,5 l'},
        {'naziv': 'Jack Daniels', 'cena': 430, 'velicina_serviranja': '30 ml'},
        {'naziv': 'Milford caj', 'cena': 180, 'velicina_serviranja': '250 ml'},
    ]
    return render(request, 'gost/karta_pica.html', {'artikli': artikli})

def racunGost(request):
    return render(request)

def oceni_nas(request):
    return render(request)