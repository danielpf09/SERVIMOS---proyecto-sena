from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path, include
from Aplicaciones.principal import views

urlpatterns = [
    path('admin/', admin.site.urls),

    # Páginas públicas
    path('', views.index, name='index'),
    path('quienesSomos/', views.quienesSomos, name='quienesSomos'),
    path('nuestrosServicios/', views.nuestrosServicios, name='nuestrosServicios'),
    path('gallery/', views.gallery, name='gallery'),
    path('preguntas/', views.preguntas, name='preguntas'),
    path('servicios/', views.servicios, name='servicios'),

    # Sectores
    path('sectorComercial/',   views.sector, {'nombre': 'comercial'},   name='sectorComercial'),
    path('sectorEducativo/',   views.sector, {'nombre': 'educativo'},   name='sectorEducativo'),
    path('sectorSalud/',       views.sector, {'nombre': 'salud'},       name='sectorSalud'),
    path('sectorResidencial/', views.sector, {'nombre': 'residencial'}, name='sectorResidencial'),
    path('sectorIndustrial/',  views.sector, {'nombre': 'industrial'},  name='sectorIndustrial'),
    path('sectorServicios/',   views.sector, {'nombre': 'servicios'},   name='sectorServicios'),

    # Autenticación
    path('login/', views.login, name='login'),
    path('registrarse/', views.registrarse, name='registrarse'),
    path('salir/', views.salir, name='salir'),
    path('accounts/', include('django.contrib.auth.urls')),

    # Área personal
    path('principal/', views.principal, name='principal'),
    path('perfil/', views.perfil, name='perfil'),
    path('sesionPersonal/', views.sesionPersonal, name='sesionPersonal'),

    # Postulación
    path('trabajaNosotros/', views.trabajaNosotros, name='trabajaNosotros'),
    path('postulacion/', views.postulacion, name='postulacion'),

    # Cotización y pago
    path('cotizar/', views.cotizar, name='cotizar'),
    path('verificar/', views.verificar, name='verificar'),
    path('pagoscotizacion/', views.cotizacionpdf, name='pagoscotizacion'),
    path('factura/', views.factura, name='factura'),
    path('factura/pdf/<int:pk>', views.SaleInvoicePdfView.as_view(), name='facturapdf'),

    # Blog y ofertas
    path('articulo1/<int:pk>', views.BlogDetail.as_view(), name='articulo1'),
    path('ofertas/<int:pk>', views.OfertasDetail.as_view(), name='ofertas'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
