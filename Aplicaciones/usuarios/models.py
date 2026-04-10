from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.

opciones=[
    [0,'Cedula de ciudadania'],
    [1,'cedula extrangera'],
]

class Custom_user(AbstractUser):
    nombre=models.CharField(db_column='Nombres', max_length=50, blank=False, null=True)
    apellidos=models.CharField(db_column='Apellidos', max_length=50, blank=False, null=True)
    tipodocumento=models.IntegerField(choices= opciones,db_column='Tipo documento',default=None,blank=False, null=True, verbose_name='Tipo de documento')
    numerodocumento=models.BigIntegerField(db_column= 'Número de documento', blank=False, null=True)
    direccion=models.CharField(db_column='Dirección', max_length=100, blank=False, null=True)
    telefono=models.BigIntegerField(db_column='Número de teléfono', blank=False, null=True)