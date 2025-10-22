# Aleksa Sekulic 0021/2022


from django.contrib.staticfiles.testing import StaticLiveServerTestCase
import base64
from projekat.models import Polje, Sto, Rezervacija, TipArtikla, Artikal, Dostava, Zaposleni, Smena
from django.utils import timezone
from django.contrib.auth.models import User
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from datetime import date, timedelta

class QRCodeGenerationTest(StaticLiveServerTestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        chrome_options = Options()
        chrome_options.add_argument("--headless")  # bez GUI-a
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--window-size=1920,1080")
        cls.driver = webdriver.Chrome(options=chrome_options)

    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()
        super().tearDownClass()

    def setUp(self):
        self.polje = Polje.objects.create(x=0, y=0)
        self.sto = Sto.objects.create(polje=self.polje)

    def test_generate_qr_code_successfully(self):
        self.driver.get(f"{self.live_server_url}/projekat/menadzer/qr_kod/")

        # Sačekaj dropdown
        select = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.NAME, "sto_id"))
        )

        # Izaberi sto
        for option in select.find_elements(By.TAG_NAME, "option"):
            if option.get_attribute("value") == str(self.sto.id):
                option.click()
                break

        # Klikni "Generiši"
        button = self.driver.find_element(By.TAG_NAME, "button")
        button.click()

        # Sačekaj da se QR kod pojavi
        img = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.TAG_NAME, "img"))
        )

        # Proveri QR kod
        self.assertTrue(img.get_attribute("src").startswith("data:image/png;base64,"))
        img_data = img.get_attribute("src").split(",")[1]
        self.assertTrue(len(base64.b64decode(img_data)) > 0)



class DostavaPageTest(StaticLiveServerTestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        chrome_options = Options()
        chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--window-size=1920,1080")
        cls.driver = webdriver.Chrome(options=chrome_options)

    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()
        super().tearDownClass()

    def setUp(self):
        # Kreiraj menadžera
        self.user = User.objects.create_user(username='menadzer', password='test123')
        self.zap = Zaposleni.objects.create(user=self.user, tip='M')

        # Kreiraj tip artikla i artikal
        self.tip_artikla = TipArtikla.objects.create(naziv="Pica")
        self.artikal = Artikal.objects.create(
            naziv="Margarita",
            tip_artikla=self.tip_artikla,
            cena=500,
            velicina_serviranja="Srednja",
            kolicina_na_stanju=10
        )

        # Kreiraj aktivnu dostavu
        self.dostava = Dostava.objects.create(
            artikal=self.artikal,
            kolicina=2,
            status="U TOKU"
        )

    def test_dostava_page_displays_table(self):
        # Prisilno prijavljivanje korisnika kroz test client
        self.client.force_login(self.user)
        sessionid = self.client.cookies['sessionid'].value

        # Otvori stranicu u Selenium
        self.driver.get(f"{self.live_server_url}/projekat/menadzer/dostave/")
        self.driver.add_cookie({'name': 'sessionid', 'value': sessionid, 'path': '/'})
        self.driver.refresh()

        # Sačekaj da se tabela pojavi
        table = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.TAG_NAME, "table"))
        )
        self.assertIsNotNone(table)


    def test_view_returns_dostava(self):
        from django.test import Client
        client = Client()
        client.force_login(self.user)
        response = client.get('/projekat/menadzer/dostave/')
        self.assertContains(response, "Margarita")

class RezervacijaPageTest(StaticLiveServerTestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        chrome_options = Options()
        chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--window-size=1920,1080")
        cls.driver = webdriver.Chrome(options=chrome_options)

    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()
        super().tearDownClass()

    def setUp(self):
        # Kreiraj menadžera
        self.user = User.objects.create_user(username='menadzer', password='test123')
        self.zap = Zaposleni.objects.create(user=self.user, tip='M')

        # Kreiraj polje i sto
        self.polje = Polje.objects.create(x=0, y=0)
        self.sto = Sto.objects.create(polje=self.polje)

        # Kreiraj rezervaciju
        self.rezervacija = Rezervacija.objects.create(
            sto=self.sto,
            datum_vreme=timezone.now(),
            ime="Lazar",
            status="U TOKU"
        )

    def test_rezervacija_page_displays_table(self):
        # Prisilno prijavljivanje korisnika kroz test client
        self.client.force_login(self.user)
        sessionid = self.client.cookies['sessionid'].value

        # Otvori stranicu u Selenium
        self.driver.get(f"{self.live_server_url}/projekat/menadzer/rezervacije/")
        self.driver.add_cookie({'name': 'sessionid', 'value': sessionid, 'path': '/'})
        self.driver.refresh()

        # Sačekaj da se tabela pojavi
        table = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.TAG_NAME, "table"))
        )
        self.assertIsNotNone(table)

    def test_view_returns_rezervacija(self):
        from django.test import Client
        client = Client()
        client.force_login(self.user)
        response = client.get('/projekat/menadzer/rezervacije/')
        self.assertContains(response, "Lazar")


class StanjeArtikalaPageTest(StaticLiveServerTestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        chrome_options = Options()
        chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--window-size=1920,1080")
        cls.driver = webdriver.Chrome(options=chrome_options)

    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()
        super().tearDownClass()

    def setUp(self):
        # Kreiraj menadžera
        self.user = User.objects.create_user(username='menadzer', password='test123')
        self.zap = Zaposleni.objects.create(user=self.user, tip='M')

        # Kreiraj tip artikla i artikal
        self.tip_artikla = TipArtikla.objects.create(naziv="Pica")
        self.artikal = Artikal.objects.create(
            naziv="Margarita",
            tip_artikla=self.tip_artikla,
            cena=500,
            velicina_serviranja="Srednja",
            kolicina_na_stanju=10
        )

    def test_stanje_artikala_page_displays_table(self):
        # Prisilno prijavljivanje korisnika kroz test client
        self.client.force_login(self.user)
        sessionid = self.client.cookies['sessionid'].value

        # Otvori stranicu u Selenium
        self.driver.get(f"{self.live_server_url}/projekat/menadzer/stanje_artikala/")
        self.driver.add_cookie({'name': 'sessionid', 'value': sessionid, 'path': '/'})
        self.driver.refresh()

        # Sačekaj da se tabela pojavi
        table = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.TAG_NAME, "table"))
        )
        self.assertIsNotNone(table)

    def test_view_returns_artikal(self):
        from django.test import Client
        client = Client()
        client.force_login(self.user)
        response = client.get('/projekat/menadzer/stanje_artikala/')
        self.assertContains(response, "Margarita")


class DodajKonobaraTest1(StaticLiveServerTestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        chrome_options = Options()
        chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--window-size=1920,1080")
        cls.driver = webdriver.Chrome(options=chrome_options)

    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()
        super().tearDownClass()

    def setUp(self):
        # Kreiraj menadžera
        self.user = User.objects.create_user(username='menadzer', password='test123')
        self.zap = Zaposleni.objects.create(user=self.user, tip='M')

        # Kreiraj dva konobara
        self.k1 = Zaposleni.objects.create(user=User.objects.create_user('konobar1', 'k1@test.com', 'test123'), tip='K')
        self.k2 = Zaposleni.objects.create(user=User.objects.create_user('konobar2', 'k2@test.com', 'test123'), tip='K')

    def test_dodaj_konobara_u_smene(self):
        from django.test import Client
        client = Client()
        client.force_login(self.user)
        sessionid = client.cookies['sessionid'].value

        # Dinamički datum + 8 dana
        target_date = date.today() + timedelta(days=8)
        shift_number = 2

        # Otvori neku stranicu da bi dodao cookie
        self.driver.get(f"{self.live_server_url}/projekat/menadzer/")
        self.driver.add_cookie({'name': 'sessionid', 'value': sessionid, 'path': '/'})
        self.driver.refresh()

        # Otvori stranicu za dodavanje konobara
        self.driver.get(f"{self.live_server_url}/projekat/projekat/menadzer/dodaj_konobara?date={target_date}&shift={shift_number}")

        # Sačekaj da se dropdown pojavi
        select_elem = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.ID, "worker"))
        )

        # Napravi Select objekat
        select = Select(select_elem)

        # Sačekaj da dropdown ima više od 1 opcije (konobari su učitani)
        WebDriverWait(self.driver, 10).until(lambda d: len(select.options) > 1)

        # Odaberi poslednju opciju (najveći ID)
        first_option_value = select.options[-1].get_attribute("value")
        select.select_by_value(first_option_value)

        # Klikni dugme "Sačuvaj"
        save_button = self.driver.find_element(By.TAG_NAME, "button")
        save_button.click()

        # Proveri da li je konobar dodat u smenu
        smena = Smena.objects.filter(datum=target_date, broj_smene=shift_number, konobar__id=first_option_value)
        self.assertTrue(smena.exists())


