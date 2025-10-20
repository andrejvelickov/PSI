#Andrej Velickov 0569/2022
from datetime import date, timedelta

from django.shortcuts import render, redirect

from projekat.models import Recenzija, Smena
from projekat.views.utils import redirect_by_role

def konobar(request):
    """
        **Opis**

        Prikazuje profil :model:`projekat.Zaposleni` ako je ulogovan i ima tip 'K'.

        **Context**

        ``prosecnaOcena``
            Prosečna ocena trenutno prijavljenog konobara.
        ``brojOcena``
            Broj ocena trenutno prijavljenog konobara.

        **Template**

        :template:`konobar/profil.html`

        :param: request: HTML request
        :return: response: HTML response ili redirect ako nije konobar
        """
    if not request.user.is_authenticated:
        return redirect('prijava')
    if request.user.zap.tip != 'K':
        return redirect_by_role(request.user)

    oceneKonobara = Recenzija.objects.filter(konobar_id = request.user.zap.id)
    brojOcena = Recenzija.objects.filter(konobar_id = request.user.zap.id).count()
    zbirOcena = 0

    for ocena in oceneKonobara:
        zbirOcena = zbirOcena + ocena.ocena

    if brojOcena != 0:
        prosecnaOcena = zbirOcena / brojOcena

    else:
        prosecnaOcena = 0

    return render(request, 'konobar/profil.html', {'prosecnaOcena': prosecnaOcena, 'brojOcena': brojOcena})

def smene(request):
    """
        **Opis**

        Prikazuje raspored :model:`projekat.Smena` za trenutnu nedelju. Svaki dan prikazuje angažovanost prijavljenog konobara po smenama.

        **Context**

        ``week_dates``
            Lista datuma za trenutnu nedelju (ponedeljak → nedelja).
        ``firstShift``
            Lista angažovanosti konobara u prvoj smeni (08:00-16:00) po danima.
        ``secondShift``
            Lista angažovanosti konobara u drugoj smeni (16:00-00:00) po danima.

        **Template**

        :template:`konobar/raspored.html`

        :param: request: HTML request
        :return: response: HTML response ili redirect ako nije konobar
        """
    if not request.user.is_authenticated:
        return redirect('prijava')
    if request.user.zap.tip != 'K':
        return redirect_by_role(request.user)

    today = date.today()
    monday = today - timedelta(days=today.weekday())
    week_dates = [monday + timedelta(days=i) for i in range(7)]

    smene = Smena.objects.filter(datum__in=week_dates)

    firstShiftDict = {day: [] for day in week_dates}
    secondShiftDict = {day: [] for day in week_dates}

    for s in smene:
        if s.broj_smene == 1 and s.konobar_id == request.user.zap.id:
            firstShiftDict[s.datum].append("X")
        elif s.broj_smene == 2 and s.konobar_id == request.user.zap.id:
            secondShiftDict[s.datum].append("X")

    firstShift = [firstShiftDict[day] for day in week_dates]
    secondShift = [secondShiftDict[day] for day in week_dates]

    return render(request, 'konobar/raspored.html', {
        'week_dates': week_dates,
        'firstShift': firstShift,
        'secondShift': secondShift
    })

def stolovi(request):
    return render(request)

def racun(request):
    return render(request)

def stavka(request):
    return render(request)