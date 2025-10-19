# Lazar Stanivukovic 0590/2022
import base64
import json
from datetime import datetime, timedelta, date
from io import BytesIO
import socket
from django.utils import timezone
import qrcode
from django.http import JsonResponse
from django.shortcuts import render, redirect
from projekat.models import Artikal, TipArtikla, Stavka, Sto, Dostava, Rezervacija, Smena, Zaposleni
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

    # --- Handle AJAX update request ---
    if request.method == "POST" and request.headers.get("x-requested-with") == "XMLHttpRequest":
        data = json.loads(request.body)
        rezervacija_id = data.get('id')
        new_status = data.get('status')

        try:
            rez = Rezervacija.objects.get(id=rezervacija_id)
            rez.status = new_status
            rez.save()
            return JsonResponse({'success': True})
        except Rezervacija.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Rezervacija ne postoji'}, status=404)

    # --- Regular GET request ---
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
        'stolovi': Sto.objects.all(),
        'now': timezone.now(),
    })

def raspored_po_smenama(request):
    if not request.user.is_authenticated:
        return redirect('prijava')
    if request.user.zap.tip != 'M':
        return redirect_by_role(request.user)

    today = date.today()
    monday = today - timedelta(days=today.weekday())
    week_dates = [monday + timedelta(days=i) for i in range(7)]

    smene = Smena.objects.filter(datum__in=week_dates)

    # Store multiple workers per day/shift as lists
    firstShiftDict = {day: [] for day in week_dates}  # 08:00 - 16:00
    secondShiftDict = {day: [] for day in week_dates}  # 16:00 - 00:00

    for s in smene:
        name = s.konobar.user.get_full_name()
        if s.broj_smene == 1:
            firstShiftDict[s.datum].append(name)
        elif s.broj_smene == 2:
            secondShiftDict[s.datum].append(name)

    # Keep them as lists (don’t join)
    firstShift = [firstShiftDict[day] for day in week_dates]
    secondShift = [secondShiftDict[day] for day in week_dates]

    return render(request, 'menadzer/raspored.html', {
        'week_dates': week_dates,
        'firstShift': firstShift,
        'secondShift': secondShift
    })

def dodaj_raspored_po_smenama(request):
    if not request.user.is_authenticated:
        return redirect('prijava')
    if request.user.zap.tip != 'M':
        return redirect_by_role(request.user)

    shifts = ["08:00h - 16:00h", "16:00h - 00:00h"]

    # Next week dates (Monday → Sunday)
    today = date.today()
    next_monday = today + timedelta(days=(7 - today.weekday()))
    week_dates = [next_monday + timedelta(days=i) for i in range(7)]

    # Fetch existing shifts for next week
    smene = Smena.objects.filter(datum__in=week_dates)

    # Store multiple workers per day/shift as lists
    firstShiftDict = {day: [] for day in week_dates}  # 08:00 - 16:00
    secondShiftDict = {day: [] for day in week_dates}  # 16:00 - 00:00

    for s in smene:
        name = s.konobar.user.get_full_name()
        if s.broj_smene == 1:
            firstShiftDict[s.datum].append(name)
        elif s.broj_smene == 2:
            secondShiftDict[s.datum].append(name)

    # Convert dicts to ordered lists matching week_dates
    firstShift = [firstShiftDict[day] for day in week_dates]
    secondShift = [secondShiftDict[day] for day in week_dates]
    # Add zipped lists for easier template looping
    week_data_first = list(zip(week_dates, firstShift))
    week_data_second = list(zip(week_dates, secondShift))
    return render(request, 'menadzer/napravi_raspored.html', {
        'shifts': shifts,
        'week_dates': week_dates,
        'firstShift': firstShift,
        'secondShift': secondShift,
        'week_data_first': week_data_first,
        'week_data_second': week_data_second
    })
def dodaj_konobara(request):
    if not request.user.is_authenticated:
        return redirect('prijava')
    if request.user.zap.tip != 'M':
        return redirect_by_role(request.user)

    date_str = request.GET.get('date')  # 'YYYY-MM-DD'
    shift = request.GET.get('shift')  # '1' or '2'

    # Convert date string to date object
    datum = date.fromisoformat(date_str)

    # Fetch all konobari
    all_konobari = Zaposleni.objects.filter(tip='K')

    # Fetch workers already assigned for this date and shift
    assigned_workers_ids = Smena.objects.filter(datum=datum, broj_smene=int(shift)).values_list('konobar', flat=True)
    assigned_konobari = all_konobari.filter(id__in=assigned_workers_ids)

    # Workers not assigned yet
    available_konobari = all_konobari.exclude(id__in=assigned_workers_ids)

    if request.method == "POST":
        selected_worker_id = request.POST.get('worker')
        if selected_worker_id:
            worker_obj = Zaposleni.objects.get(id=selected_worker_id)
            # Create new Smena entry
            Smena.objects.create(konobar=worker_obj, datum=datum, broj_smene=int(shift))

        # After saving, redirect to napravi_raspored page
        shifts = ["08:00h - 16:00h", "16:00h - 00:00h"]

        # Next week dates (Monday → Sunday)
        today = date.today()
        next_monday = today + timedelta(days=(7 - today.weekday()))
        week_dates = [next_monday + timedelta(days=i) for i in range(7)]

        # Fetch existing shifts for next week
        smene = Smena.objects.filter(datum__in=week_dates)

        # Store multiple workers per day/shift as lists
        firstShiftDict = {day: [] for day in week_dates}  # 08:00 - 16:00
        secondShiftDict = {day: [] for day in week_dates}  # 16:00 - 00:00

        for s in smene:
            name = s.konobar.user.get_full_name()
            if s.broj_smene == 1:
                firstShiftDict[s.datum].append(name)
            elif s.broj_smene == 2:
                secondShiftDict[s.datum].append(name)

        # Convert dicts to ordered lists matching week_dates
        firstShift = [firstShiftDict[day] for day in week_dates]
        secondShift = [secondShiftDict[day] for day in week_dates]

        # Add zipped lists for easier template looping
        week_data_first = list(zip(week_dates, firstShift))
        week_data_second = list(zip(week_dates, secondShift))

        return render(request, 'menadzer/napravi_raspored.html', {
            'shifts': shifts,
            'week_dates': week_dates,
            'firstShift': firstShift,
            'secondShift': secondShift,
            'week_data_first': week_data_first,
            'week_data_second': week_data_second
        })

    return render(request, 'menadzer/dodaj_konobara.html', {
        'date': datum,
        'shift': shift,
        'assigned_konobari': assigned_konobari,
        'available_konobari': available_konobari
    })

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