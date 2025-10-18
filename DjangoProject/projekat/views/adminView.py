from django.contrib.auth.models import User
from django.db.models import Avg
from django.shortcuts import render, redirect, get_object_or_404

from projekat.forms import ZaposleniForm, ArtikalForm
from projekat.models import Zaposleni, Recenzija, Artikal
from projekat.views.utils import redirect_by_role

def admin(request):
    if not request.user.is_authenticated:
        return redirect('prijava')
    if request.user.zap.tip != 'A':
        return redirect_by_role(request.user)
    return render(request, 'admin/profil.html')
    return render(request, 'admin/profil.html')

def zaposleni(request):
    if not request.user.is_authenticated:
        return redirect('prijava')

    if request.user.zap.tip != 'A':
        return redirect_by_role(request.user)

    if request.method == "POST":
        id = request.POST.get('id')
        if id:
            zaposleni = get_object_or_404(Zaposleni, id=id)
            zaposleni.delete()
            return redirect('zaposleni')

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

    if request.user.zap.tip != 'A':
        return redirect_by_role(request.user)

    if request.method == 'POST':
        form = ZaposleniForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            user = User.objects.create_user(
                username=data['username'],
                first_name=data['first_name'],
                last_name=data['last_name'],
                email=data['email'],
                password=data['password']
            )
            Zaposleni.objects.create(user=user, tip=data['tip'])
            return redirect('zaposleni')
    else:
        form = ZaposleniForm()

    return render(request, 'admin/dodaj_zaposlenog.html', {'form': form})

def artikli(request):
    if not request.user.is_authenticated:
        return redirect('prijava')

    if request.user.zap.tip != 'A':
        return redirect_by_role(request.user)

    artikli = Artikal.objects.all()
    artikli_lista = []
    for a in artikli:

        artikli_lista.append({
            'id': a.id,
            'naziv': a.naziv,
            'tip': a.tip_artikla,
            'cena': a.cena
        })

    return render(request, 'admin/artikal.html', {'artikli': artikli_lista})

def dodaj_artikal(request):
    if not request.user.is_authenticated:
        return redirect('prijava')

    if request.user.zap.tip != 'A':
        return redirect_by_role(request.user)

    if request.method == 'POST':
        form = ArtikalForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            Artikal.objects.create(tip_artikla=data['tip'], naziv=data['naziv'], cena=data['cena'],kolicina_na_stanju=0)
            return redirect('artikli')
    else:
        form = ArtikalForm()

    return render(request, 'admin/dodaj_artikal.html', {'form': form})

def promeni_cenu(request):
    if not request.user.is_authenticated:
        return redirect('prijava')

    if request.user.zap.tip != 'A':
        return redirect_by_role(request.user)

    if request.method == 'POST' and 'nova_cena' in request.POST:
        id = request.POST.get('id')
        nova_cena = request.POST.get('nova_cena')

        try:
            artikal = Artikal.objects.get(id=id)
        except Artikal.DoesNotExist:
            return render(request, 'admin/artikli.html', {'error': 'Artikal nije pronađen.'})

        # Validacija cene
        if not nova_cena or nova_cena.strip() == "":
            return render(request, 'admin/promeni_cenu.html', {
                'artikal': artikal,
                'error': 'Molimo unesite novu cenu.'
            })

        artikal.cena = nova_cena
        artikal.save()
        return redirect('artikli')

    elif request.method == 'POST':
        id = request.POST.get('id')
        try:
            artikal = Artikal.objects.get(id=id)
        except Artikal.DoesNotExist:
            return redirect('artikli')
        return render(request, 'admin/promeni_cenu.html', {'artikal': artikal})

    else:
        id = request.GET.get('id')
        artikal = Artikal.objects.filter(id=id).first()
        return render(request, 'admin/promeni_cenu.html', {'artikal': artikal})


def tipovi_artikala(request):
    return render(request)

def dodaj_tip_artikla(request):
    return render(request)

def raspored_stolova(request):
    return render(request)

