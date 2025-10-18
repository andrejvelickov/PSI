from django.contrib.auth.models import User
from django.db import models

# Create your models here.
class Zaposleni(models.Model):
    """
    vrednosti za tip: 'K' - konobar, 'M' - menadzer, 'A' - admin
    iz user-a se pristupa zaposlenom preko polja zap
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='zap')
    tip = models.CharField(max_length=1)
    def __str__(self):
        return self.user.first_name + ' ' + self.user.last_name
    class Meta:
        db_table = 'zaposleni'


class TipArtikla(models.Model):
    naziv = models.CharField(max_length=45)
    def __str__(self):
        return self.naziv
    class Meta:
        db_table = 'tip_artikla'


class Artikal(models.Model):
    tip_artikla = models.ForeignKey(TipArtikla, on_delete=models.CASCADE)
    naziv = models.CharField(max_length=45)
    cena = models.IntegerField()
    velicina_serviranja = models.CharField(max_length=45)
    kolicina_na_stanju = models.IntegerField()
    def __str__(self):
        return self.naziv
    class Meta:
        db_table = 'artikal'


class Dostava(models.Model):
    """
    vrednosti za status: 'U TOKU', 'REALIZOVANA', 'OTKAZANA'
    """
    artikal = models.ForeignKey(Artikal, on_delete=models.CASCADE)
    kolicina = models.IntegerField()
    jedinicna_cena = models.IntegerField()
    status = models.CharField(max_length=15)
    class Meta:
        db_table = 'dostava'


class Polje(models.Model):
    """
    predstavlja polja koja su deo lokala (polja koja nisu deo se ne cuvaju)
    """
    x = models.IntegerField()
    y = models.IntegerField()
    class Meta:
        db_table = 'polje'


class Sto(models.Model):
    polje = models.ForeignKey(Polje, on_delete=models.CASCADE)
    class Meta:
        db_table = 'sto'


class Rezervacija(models.Model):
    """
    vrednosti za status: 'U TOKU', 'REALIZOVANA', 'OTKAZANA'
    """
    sto = models.ForeignKey(Sto, on_delete=models.CASCADE)
    datum_vreme = models.DateTimeField()
    ime = models.CharField(max_length=45)
    status = models.CharField(max_length=15)
    class Meta:
        db_table = 'rezervacija'


class Racun(models.Model):
    """
    vrednosti za status: 'O' - otvoren, 'Z' - zatvoren
    """
    konobar = models.ForeignKey(Zaposleni, on_delete=models.CASCADE)
    sto = models.ForeignKey(Sto, on_delete=models.CASCADE)
    status = models.CharField(max_length=1)
    class Meta:
        db_table = 'racun'


class Stavka(models.Model):
    racun = models.ForeignKey(Racun, on_delete=models.CASCADE)
    artikal = models.ForeignKey(Artikal, on_delete=models.CASCADE)
    kolicina = models.IntegerField()
    cena = models.IntegerField()
    class Meta:
        db_table = 'stavka'


class Recenzija(models.Model):
    racun = models.ForeignKey(Racun, on_delete=models.CASCADE)
    konobar = models.ForeignKey(Zaposleni, on_delete=models.CASCADE)
    ocena = models.FloatField()
    class Meta:
        db_table = 'recenzija'


class Smena(models.Model):
    konobar = models.ForeignKey(Zaposleni, on_delete=models.CASCADE)
    datum = models.DateField()
    broj_smene = models.IntegerField()
    class Meta:
        db_table = 'smena'