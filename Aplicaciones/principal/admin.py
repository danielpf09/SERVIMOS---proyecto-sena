from django.contrib import admin
from.models import *
from Aplicaciones.usuarios.models import Custom_user



#admin.site.register (Ciudad)
@admin.register (Ciudad)
class CiudadAdmin (admin.ModelAdmin):
    list_display = ('idciudad','nombre')
    search_fields = ['nombre']
    list_editable = ['nombre']
    list_filter = ['nombre']
    list_per_page = 10
    pass

#admin.site.register (Departamento)
@admin.register (Departamento)
class ContratoAdmin (admin.ModelAdmin):
    list_display=('iddepartamento','nombre')
    search_fields = ['nombre']
    list_editable = []
    list_filter = ['nombre']
    list_per_page = 10
    pass

#admin.site.register (Empresa)
@admin.register (Empresa)
class EmpresaAdmin (admin.ModelAdmin):
    list_display = ('idempresa','ciudad_id','direccion','nit','telefonofijo', 'telefonomovil','correo')
    search_fields = ['nit']
    list_editable = ['telefonofijo', 'telefonomovil']
    list_filter = []
    list_per_page = 10
    pass


#admin.site.register (Sectores)
@admin.register (Sectores)
class SectoresAdmin (admin.ModelAdmin):
    list_display = ('idsectores', 'sector')
    search_fields = ['sector', ]
    list_editable = []
    list_filter = ['sector', ]
    list_per_page = 10
    pass


@admin.register (Postulacion)
class PostulacionAdmin (admin.ModelAdmin):
    list_display = ('nombreCompleto','nacionalidad','correo','telefonofijo','profesión','experiencia','archivo')
    search_fields = ['nombreCompleto']
    list_editable = []
    list_filter =  []
    list_per_page = 10
    pass

@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ('titulo','texto','articulo')
    search_fields = ['titulo']
    list_editable = []
    list_filter = []
    list_per_page = 10
    pass

@admin.register(Servicios)
class ServiciosAdmin(admin.ModelAdmin):
    list_display = ('titulo','texto','precio')
    search_fields = ['titulo']
    list_editable = []
    list_filter = []
    list_per_page = 10
    pass

@admin.register(Ofertas)
class OfertasAdmin(admin.ModelAdmin):
    list_display = ('titulo','requisitos','articulo','horario','empresaCiudad','precio')
    search_fields = ['titulo']
    list_editable = []
    list_filter = []
    list_per_page = 10
    pass

@admin.register(Cotizacion)
class CotizacionAdmin(admin.ModelAdmin):
    list_display = ('nombreCompleto','sectores','tipoServicio','ciudad','fecha','correo')
    search_fields = ['nombreCompleto']
    list_editable = []
    list_filter = []
    list_per_page = 10
    pass

@admin.register(Preguntas)
class PreguntasAdmin(admin.ModelAdmin):
    list_display = ('titulo','texto')
    search_fields = ['titulo']
    list_editable = []
    list_filter = []
    list_per_page = 10
    pass

@admin.register(Custom_user)
class Custom_userAdmin(admin.ModelAdmin):
    list_display = ('username',"nombre","apellidos","tipodocumento","numerodocumento","direccion","telefono","email")
    search_fields = ['nombre']
    list_editable = []
    list_filter = []
    list_per_page = 10
    pass
