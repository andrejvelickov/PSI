from django.shortcuts import render, redirect

from projekat.models import Artikal, Sto, Racun, Stavka, Recenzija


def pocetna(request):
    return render(request, 'gost/pocetna.html', {'ime': 'Restoran Franš', 'id': request.session.get('id')})

def karta_pica(request):
    artikli = Artikal.objects.all()
    return render(request, 'gost/karta_pica.html', {'artikli': artikli})

def racun_gost(request, id):
    konobar = None
    stavke = None
    ukupno = 0
    try:
        sto = Sto.objects.get(id=id)
        racun = Racun.objects.get(sto=sto, status='O')
        konobar = racun.konobar
        stavke = Stavka.objects.filter(racun=racun)
        for s in stavke:
            ukupno += s.cena
    except:
        pass
    return render(request, 'gost/racun.html', {'konobar': konobar, 'stavke': stavke, 'ukupno': ukupno})

def oceni_nas(request):
    if request.method == 'POST':
        id = request.session.get('id')
        if id:
            ocena = request.POST.get('ocena')
            if ocena:
                try:
                    sto = Sto.objects.get(id=id)
                    racun = Racun.objects.get(sto=sto, status='O')
                    recenzija = Recenzija.objects.filter(racun=racun).first()
                    if recenzija:
                        recenzija.ocena = ocena
                        recenzija.save()
                    else:
                        Recenzija.objects.create(ocena=ocena, racun=racun, konobar=racun.konobar)
                except:
                    pass
        return redirect('pocetna')
    return render(request, 'gost/oceni_nas.html')

def ulaz(request, id):
    request.session['id'] = id
    return redirect('pocetna')