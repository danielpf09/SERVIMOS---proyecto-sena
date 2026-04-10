from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model
from django.core.validators import RegexValidator
from .models import Postulacion, Cotizacion, Pago

User = get_user_model()

NAME_VALIDATOR = RegexValidator(r'^[a-zA-Z]+', "Solo se permiten letras")


class CustomUserCreationForm(UserCreationForm):
    email = forms.CharField(required=True)
    nombre = forms.CharField(max_length=50, validators=[NAME_VALIDATOR])
    apellidos = forms.CharField(max_length=50, validators=[NAME_VALIDATOR])

    class Meta:
        model = User
        fields = ('username', 'nombre', 'apellidos', 'tipodocumento', 'numerodocumento',
                  'direccion', 'telefono', 'email', 'password1', 'password2')


class PostulacionForm(forms.ModelForm):
    archivo = forms.FileField(required=True)
    nombreCompleto = forms.CharField(max_length=50, validators=[NAME_VALIDATOR])
    nacionalidad = forms.CharField(max_length=50, validators=[NAME_VALIDATOR])
    profesion = forms.CharField(max_length=100, validators=[NAME_VALIDATOR])
    experiencia = forms.CharField(max_length=100, validators=[NAME_VALIDATOR])

    class Meta:
        model = Postulacion
        fields = ('nombreCompleto', 'nacionalidad', 'correo', 'telefonofijo',
                  'experiencia', 'profesion', 'archivo')


class CotizacionForm(forms.ModelForm):
    nombreCompleto = forms.CharField(max_length=55, validators=[NAME_VALIDATOR])
    ciudad = forms.CharField(max_length=20, validators=[NAME_VALIDATOR])

    class Meta:
        model = Cotizacion
        fields = ('nombreCompleto', 'sectores', 'tipoServicio', 'celular',
                  'direccion', 'ciudad', 'fecha', 'correo')


class PagoForm(forms.ModelForm):
    nombrePropietario = forms.CharField(max_length=40, validators=[NAME_VALIDATOR])

    class Meta:
        model = Pago
        fields = ('tipoTarjeta', 'nombrePropietario', 'numeroTarjeta', 'ccv', 'fecha')
