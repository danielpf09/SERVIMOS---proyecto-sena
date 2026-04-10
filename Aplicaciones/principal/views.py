from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.views.generic.detail import DetailView
from django.views.generic import View
from django.contrib.auth import authenticate, login as Auth_login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import permission_required
from django.template.loader import get_template
from django.urls import reverse_lazy

from .forms import CustomUserCreationForm, PostulacionForm, CotizacionForm, PagoForm
from .models import Ofertas, Blog, Preguntas, Servicios, Cotizacion, Postulacion
from Aplicaciones.usuarios.models import Custom_user


# --- Páginas públicas ---

def index(request):
    ofertas = Ofertas.objects.all()
    blog = Blog.objects.all()
    return render(request, 'index.html', {'ofertas': ofertas, 'blog': blog})


def quienesSomos(request):
    return render(request, 'pages/quienesSomos.html')


def nuestrosServicios(request):
    return render(request, 'pages/nuestrosServicios.html')


def gallery(request):
    return render(request, 'pages/gallery.html')


def preguntas(request):
    preguntas = Preguntas.objects.all()
    return render(request, 'pages/preguntas.html', {'preguntas': preguntas})


def servicios(request):
    servicios = Servicios.objects.all()
    return render(request, 'pages/servicios.html', {'servicios': servicios})


# --- Sectores: una sola vista para los 6 sectores ---

SECTOR_TEMPLATES = {
    'comercial':   'pages/sectorComercial.html',
    'educativo':   'pages/sectorEducativo.html',
    'salud':       'pages/sectorSalud.html',
    'residencial': 'pages/sectorResidencial.html',
    'industrial':  'pages/sectorIndustrial.html',
    'servicios':   'pages/sectorServicios.html',
}

def sector(request, nombre):
    template = SECTOR_TEMPLATES.get(nombre)
    if not template:
        return HttpResponse('Sector no encontrado', status=404)
    return render(request, template)


# --- Autenticación ---

def login(request):
    return render(request, 'registration/login.html')


def registrarse(request):
    data = {'form': CustomUserCreationForm()}
    if request.method == 'POST':
        formulario = CustomUserCreationForm(data=request.POST)
        if formulario.is_valid():
            formulario.save()
            user = authenticate(
                username=formulario.cleaned_data['username'],
                password=formulario.cleaned_data['password1']
            )
            Auth_login(request, user)
            return redirect(to='principal')
        data['form'] = formulario
    return render(request, 'registration/registrarse.html', data)


def salir(request):
    logout(request)
    return redirect('index')


# --- Área personal ---

def principal(request):
    ofertas = Ofertas.objects.all()
    blog = Blog.objects.all()
    if request.method == 'POST':
        form = CotizacionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(to='pagoscotizacion')
    else:
        form = CotizacionForm()
    return render(request, 'pages/principal.html', {'ofertas': ofertas, 'blog': blog, 'form': form})


def perfil(request):
    usuario = Custom_user.objects.get(pk=request.user.pk)
    return render(request, 'pages/miperfil.html', {'perfil': usuario})


def sesionPersonal(request):
    return render(request, 'pages/sesionPersonal.html')


def trabajador(request):
    return render(request, 'trabajadores/trabajador.html')


# --- Postulación ---

def trabajaNosotros(request):
    if request.method == 'POST':
        form = PostulacionForm(request.POST, files=request.FILES)
        if form.is_valid():
            form.save()
            return redirect(to='postulacion')
    else:
        form = PostulacionForm()
    return render(request, 'pages/trabajaNosotros.html', {'form': form})


def postulacion(request):
    return render(request, 'pages/contratacion.html')


# --- Cotización y pago ---

def cotizar(request):
    if request.method == 'POST':
        form = CotizacionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(to='pagoscotizacion')
    else:
        form = CotizacionForm()
    return render(request, 'pages/cotizar.html', {'form': form})


def verificar(request):
    cotizacion = Cotizacion.objects.last()
    return render(request, 'pages/verificar.html', {'cotizacion': cotizacion})


def pago(request):
    if request.method == 'POST':
        form = PagoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(to='verificar')
    else:
        form = PagoForm()
    return render(request, 'pages/pago.html', {'form': form})


def cotizacionpdf(request):
    cotizacion = Cotizacion.objects.last()
    if request.method == 'POST':
        form = PagoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(to='verificar')
    else:
        form = PagoForm()
    return render(request, 'pages/pago.html', {'form': form, 'cotizacion': cotizacion})


def factura(request):
    return render(request, 'pages/factura.html')


# --- Vistas basadas en clases ---

class BlogDetail(DetailView):
    model = Blog
    template_name = 'pages/articulo1.html'


class OfertasDetail(DetailView):
    model = Ofertas
    template_name = 'pages/ofertas.html'


class SaleInvoicePdfView(View):
    def get(self, request, *args, **kwargs):
        return HttpResponse('Generación de PDF no disponible en este entorno.')
