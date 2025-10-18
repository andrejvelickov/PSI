import base64
from datetime import datetime, timedelta
from io import BytesIO
import socket

import qrcode
from django.shortcuts import render, redirect


from projekat.models import Artikal, TipArtikla, Stavka, Sto, Dostava, Rezervacija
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
        # Fetch all deliveries currently "U TOKU"
    aktivne_dostave = Dostava.objects.filter(status="U TOKU")

    return render(request, 'menadzer/dostava.html', {
        'dostave': aktivne_dostave
    })

def dodaj_dostavu(request):
    # da se implementira dugme napravi novu dostavu
    if not request.user.is_authenticated:
        return redirect('prijava')
    if request.user.zap.tip != 'M':
        return redirect_by_role(request.user)

    if request.method == 'POST':
        artikal_id = request.POST.get('artikal')
        kolicina = request.POST.get('kolicina')


        # Find the selected article
        try:
            artikal = Artikal.objects.get(id=artikal_id)
        except Artikal.DoesNotExist:
            return render(request, 'menadzer/napravi_dostavu.html', {
                'artikli': Artikal.objects.all(),
                'error': 'Izabrani artikal ne postoji.'
            })

        # Create a new Dostava
        Dostava.objects.create(
            artikal=artikal,
            kolicina=kolicina,

            status="U TOKU"
        )

        # Redirect back to the deliveries page
        return redirect('dostave')

        # GET request → show empty form
    artikli = Artikal.objects.all()
    return render(request, 'menadzer/napravi_dostavu.html', {'artikli': artikli})

def rezervacije(request):
    if not request.user.is_authenticated:
        return redirect('prijava')
    if request.user.zap.tip != 'M':
        return redirect_by_role(request.user)
    aktivne_rezervacije = Rezervacija.objects.filter(status="U TOKU")

    return render(request, 'menadzer/rezervacija.html', {
        'rezervacije': aktivne_rezervacije
    })

def dodaj_rezervaciju(request):
    if not request.user.is_authenticated:
        return redirect('prijava')
    if request.user.zap.tip != 'M':
        return redirect_by_role(request.user)

    if request.method == 'POST':
        sto_id = request.POST.get('sto')
        datum_vreme = request.POST.get('datum_vreme')
        ime = request.POST.get('ime')

        try:
            sto = Sto.objects.get(id=sto_id)
        except Sto.DoesNotExist:
            return render(request, 'menadzer/napravi_rezervaciju.html', {
                'stolovi': Sto.objects.all(),
                'error': 'Izabrani sto ne postoji.'
            })

        Rezervacija.objects.create(
            sto=sto,
            datum_vreme=datum_vreme,
            ime=ime,
            status="U TOKU"
        )

        return redirect('rezervacije')

    return render(request, 'menadzer/napravi_rezervaciju.html', {
        'stolovi': Sto.objects.all()
    })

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
    artikli = Artikal.objects.all()
    tipovi = TipArtikla.objects.all()
    return render(request, 'menadzer/statistika.html', {
        'artikli': artikli,
        'tipovi': tipovi
    })

def napravi_statistiku(request):
    if not request.user.is_authenticated:
        return redirect('prijava')
    if request.user.zap.tip != 'M':
        return redirect_by_role(request.user)

    if request.method == 'POST':
        izbor = request.POST.get('tip_artikla')  # može biti 'tip_3' ili 'artikal_5'
        interval_str = request.POST.get('vremenski_interval', '')

        # Ako polja nisu popunjena, vrati na formu sa porukom
        if not izbor or not interval_str:
            return redirect('statistika')

        interval_dana = int(interval_str)
        pocetak = datetime.now() - timedelta(days=interval_dana)

        # Odredi da li je izabran tip ili artikal
        artikli = Artikal.objects.all()
        naziv_filtera = None

        if izbor.startswith('tip_'):
            tip_id = int(izbor.split('_')[1])
            artikli = artikli.filter(tip_artikla_id=tip_id)
            naziv_filtera = TipArtikla.objects.get(id=tip_id).naziv

        elif izbor.startswith('artikal_'):
            artikal_id = int(izbor.split('_')[1])
            artikli = artikli.filter(id=artikal_id)
            naziv_filtera = Artikal.objects.get(id=artikal_id).naziv

        # Nađi stavke u datom periodu za odabrane artikle
        stavke = Stavka.objects.filter(
            racun__status='Z',
            racun__sto__rezervacija__datum_vreme__gte=pocetak,
            artikal__in=artikli
        )

        # Izračunaj ukupan prihod po artiklu
        statistika = {}
        for s in stavke:
            naziv = s.artikal.naziv
            statistika[naziv] = statistika.get(naziv, 0) + s.cena * s.kolicina

        return render(request, 'menadzer/statistika_rezultat.html', {
            'statistika': statistika,
            'naziv_filtera': naziv_filtera,
            'interval': interval_dana
        })

        # Ako neko dođe GET-om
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