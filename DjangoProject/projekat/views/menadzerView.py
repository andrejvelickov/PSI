import base64
from datetime import datetime, timedelta
from io import BytesIO
import socket

import qrcode
from django.shortcuts import render, redirect


from projekat.models import Artikal, TipArtikla, Stavka, Sto
from projekat.views.utils import redirect_by_role


def menadzer(request):
    if not request.user.is_authenticated:
        return redirect('prijava')
    if request.user.zap.tip != 'M':
        return redirect_by_role(request.user)
    return render(request, 'menadzer/profil.html')

def dostave(request):
    if not request.user.is_authenticated:
        return redirect('prijava')
    if request.user.zap.tip != 'M':
        return redirect_by_role(request.user)
    return render(request, 'menadzer/dostava.html')

def dodaj_dostavu(request):
    # da se implementira dugme napravi novu dostavu
    return render(request)

def rezervacije(request):
    if not request.user.is_authenticated:
        return redirect('prijava')
    if request.user.zap.tip != 'M':
        return redirect_by_role(request.user)
    return render(request, 'menadzer/rezervacija.html')

def dodaj_rezervaciju(request):
    return render(request)

def raspored_po_smenama(request):
    if not request.user.is_authenticated:
        return redirect('prijava')
    if request.user.zap.tip != 'M':
        return redirect_by_role(request.user)
    shifts = range(7)
    return render(request, 'menadzer/raspored.html',{'shifts': shifts})

def dodaj_raspored_po_smenama(request):
    if not request.user.is_authenticated:
        return redirect('prijava')
    if request.user.zap.tip != 'M':
        return redirect_by_role(request.user)
    shifts = ["08:00h - 16:00h", "16:00h - 00:00h"]
    return render(request, 'menadzer/napravi_raspored.html',{'shifts': shifts})

def dodaj_konobara(request):
    if not request.user.is_authenticated:
        return redirect('prijava')
    if request.user.zap.tip != 'M':
        return redirect_by_role(request.user)

    return  render(request, 'menadzer/dodaj_konobara.html')

def dodaj_konobara_u_raspored(request):
    if not request.user.is_authenticated:
        return redirect('prijava')
    if request.user.zap.tip != 'M':
        return redirect_by_role(request.user)
    # neka logika ubacivanja konobara u raspored
    shifts = ["08:00h - 16:00h", "16:00h - 00:00h"]
    return render(request, 'menadzer/napravi_raspored.html',{'shifts': shifts})

def stanje_artikala(request):
    if not request.user.is_authenticated:
        return redirect('prijava')
    if request.user.zap.tip != 'M':
        return redirect_by_role(request.user)
    artikli = Artikal.objects.all()
    return render(request, 'menadzer/stanje.html', {'artikli': artikli})

def statistika(request):
    if not request.user.is_authenticated:
        return redirect('prijava')
    if request.user.zap.tip != 'M':
        return redirect_by_role(request.user)
    tipovi = TipArtikla.objects.all()
    return render(request, 'menadzer/statistika.html', {'tipovi': tipovi})

def napravi_statistiku(request):
    if not request.user.is_authenticated:
        return redirect('prijava')
    if request.user.zap.tip != 'M':
        return redirect_by_role(request.user)

    if request.method == 'POST':
        tip_id = request.POST.get('tip_artikla')
        interval_dana = int(request.POST.get('vremenski_interval', 7))

        # Filtriraj artikle po tipu
        artikli = Artikal.objects.all()
        if tip_id:
            artikli = artikli.filter(tip_artikla_id=tip_id)

        # Izračunaj vremenski interval
        pocetak = datetime.now() - timedelta(days=interval_dana)

        # Nađi sve račune i stavke koje su u tom periodu
        stavke = Stavka.objects.filter(
            racun__status='Z',
            racun__sto__rezervacija__datum_vreme__gte=pocetak
        ).filter(artikal__in=artikli)

        # Možeš ovde da računaš statistiku, npr. ukupan prihod po artiklu
        statistika = {}
        for s in stavke:
            naziv = s.artikal.naziv
            statistika[naziv] = statistika.get(naziv, 0) + s.cena * s.kolicina

        return render(request, 'menadzer/statistika_rezultat.html', {
            'statistika': statistika,
            'tip': TipArtikla.objects.get(id=tip_id) if tip_id else None,
            'interval': interval_dana
        })

        # Ako neko samo dođe GET-om bez slanja forme
    return redirect('statistika')
def qr_kod(request):
    if request.method == "POST":
        id = int(request.POST['sto_id'])
        buffer = generate_qr(id)
        qr = base64.b64encode(buffer.getvalue()).decode()
    else:
        qr = None
    return render(request, 'menadzer/qr_kod.html', {'stolovi': Sto.objects.all(), 'qr': qr})

def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
    finally:
        s.close()
    return ip

def generate_qr(id):
    ip = get_local_ip()
    url = f"http://{ip}:8000/projekat/ulaz/{id}/"

    qr = qrcode.QRCode(
        version=1,
        box_size=10,
        border=4
    )
    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")

    buffer = BytesIO()
    img.save(buffer, format="PNG")
    buffer.seek(0)
    return buffer