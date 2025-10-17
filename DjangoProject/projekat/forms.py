from django import forms

TIP_ZAPOSLENOG_CHOICES = [
    ('K', 'Konobar'),
    ('M', 'Menadžer'),
    ('A', 'Administrator'),
]

class ZaposleniForm(forms.Form):
    first_name = forms.CharField(
        label='Ime',
        max_length=150,
        required=True,
        widget=forms.TextInput(attrs={'style':'padding:8px; font-size:1em; width:200px;'}),
        error_messages={'required': 'Molimo unesite ime.'}
    )
    last_name = forms.CharField(
        label='Prezime',
        max_length=150,
        required=True,
        widget=forms.TextInput(attrs={'style':'padding:8px; font-size:1em; width:200px;'}),
        error_messages={'required': 'Molimo unesite prezime.'}
    )
    email = forms.EmailField(
        label='Email',
        required=True,
        widget=forms.EmailInput(attrs={'style':'padding:8px; font-size:1em; width:200px;'}),
        error_messages={'required': 'Molimo unesite email.'}
    )
    username = forms.CharField(
        label='Korisničko ime',
        max_length=150,
        required=True,
        widget=forms.TextInput(attrs={'style':'padding:8px; font-size:1em; width:200px;'}),
        error_messages={'required': 'Molimo unesite korisničko ime.'}
    )
    password = forms.CharField(
        label='Lozinka',
        required=True,
        widget=forms.PasswordInput(attrs={'style':'padding:8px; font-size:1em; width:200px;'}),
        error_messages={'required': 'Molimo unesite lozinku.'}
    )
    tip = forms.ChoiceField(
        label='Tip zaposlenog',
        choices=TIP_ZAPOSLENOG_CHOICES,
        widget=forms.RadioSelect,
        required=True,
        error_messages={'required': 'Molimo izaberite tip zaposlenog.'}
    )