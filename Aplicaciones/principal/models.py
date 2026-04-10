# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class AuthGroup(models.Model):
    name = models.CharField(unique=True, max_length=150)

    class Meta:
        managed = False
        db_table = 'auth_group'


class AuthGroupPermissions(models.Model):
    id = models.BigAutoField(primary_key=True)
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)
    permission = models.ForeignKey('AuthPermission', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_group_permissions'
        unique_together = (('group', 'permission'),)


class AuthPermission(models.Model):
    name = models.CharField(max_length=255)
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING)
    codename = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'auth_permission'
        unique_together = (('content_type', 'codename'),)


class AuthUser(models.Model):
    password = models.CharField(max_length=128)
    last_login = models.DateTimeField(blank=True, null=True)
    is_superuser = models.IntegerField()
    username = models.CharField(unique=True, max_length=150)
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)
    email = models.CharField(max_length=254)
    is_staff = models.IntegerField()
    is_active = models.IntegerField()
    date_joined = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'auth_user'


class AuthUserGroups(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_user_groups'
        unique_together = (('user', 'group'),)


class AuthUserUserPermissions(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    permission = models.ForeignKey(AuthPermission, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_user_user_permissions'
        unique_together = (('user', 'permission'),)

class DjangoAdminLog(models.Model):
    action_time = models.DateTimeField()
    object_id = models.TextField(blank=True, null=True)
    object_repr = models.CharField(max_length=200)
    action_flag = models.PositiveSmallIntegerField()
    change_message = models.TextField()
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING, blank=True, null=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'django_admin_log'


class DjangoContentType(models.Model):
    app_label = models.CharField(max_length=100)
    model = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'django_content_type'
        unique_together = (('app_label', 'model'),)


class DjangoMigrations(models.Model):
    id = models.BigAutoField(primary_key=True)
    app = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    applied = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_migrations'


class DjangoSession(models.Model):
    session_key = models.CharField(primary_key=True, max_length=40)
    session_data = models.TextField()
    expire_date = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_session'



class Cargos(models.Model):
    idcargos = models.AutoField(primary_key=True)
    nombredecargo = models.CharField(max_length=45)
    detalle = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'cargos'


class Ciudad(models.Model):
    idciudad = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=45)

    class Meta:
        managed = True
        db_table = 'ciudad'

class Contrato(models.Model):
    idcontrato = models.AutoField(primary_key=True)
    tipocontra_idtipocontra = models.ForeignKey('Tipocontra', models.DO_NOTHING, db_column='tipocontra_idtipocontra')
    fechainicio = models.DateField(blank=True,null=True)
    terminocondicones = models.TextField(max_length=500)
    fechatermino = models.DateField(blank=True,null=True)
    ejecontractual = models.ForeignKey('Ejecontractual', models.DO_NOTHING)
    valorservi = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'contrato'


class Departamento(models.Model):
    iddepartamento = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=45)

    class Meta:
        managed = True
        db_table = 'departamento'


class Detfac(models.Model):
    iddetfac = models.AutoField(primary_key=True)
    factura_idfactura = models.ForeignKey('Factura', models.DO_NOTHING, db_column='factura_idfactura')
    detalle = models.CharField(max_length=500)
    observacion = models.CharField(max_length=100)
    subtotal = models.CharField(max_length=45)
    total = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'Detalle de factura'


class Difperfil(models.Model):
    iddifperfil = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=45)
    modusu_idmodusu = models.ForeignKey('Modusu', models.DO_NOTHING, db_column='modusu_idmodusu')

    class Meta:
        managed = False
        db_table = 'difperfil'


class Ejecontractual(models.Model):
    idejecucioncontrctual = models.AutoField(primary_key=True)
    cajacompensacion = models.CharField(max_length=45)
    seguridadsocial = models.CharField(max_length=45)
    riesgoslaborales = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'ejecontractual'


class Empresa(models.Model):
    idempresa = models.AutoField(primary_key=True)
    departamento = models.ForeignKey(Departamento, models.DO_NOTHING)
    ciudad = models.ForeignKey(Ciudad, models.DO_NOTHING)
    direccion = models.CharField(max_length=45)
    nit = models.CharField(db_column='NIT', max_length=45)  # Field name made lowercase.
    telefonofijo = models.BigIntegerField(blank=True,null=True)
    telefonomovil = models.BigIntegerField(blank=True,null=True)
    correo = models.CharField(max_length=45)

    class Meta:
        managed = True
        db_table = 'empresa'


class Estadocivil(models.Model):
    idestadocivil = models.AutoField(primary_key=True)
    estado = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'estadocivil'


class Estadovacant(models.Model):
    idestadovacant = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=45)
    detalle = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'estadovacant'


class Factura(models.Model):
    idfactura = models.AutoField(primary_key=True)
    pagoservicio_idpagoservicio = models.ForeignKey('Pagoservicio', models.DO_NOTHING, db_column='pagoservicio_idpagoservicio')
    numfac = models.CharField(max_length=45)
    fechfac = models.CharField(max_length=45)
    cliente = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'factura'


class Genero(models.Model):
    idgenero = models.AutoField(primary_key=True)
    genero = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'genero'


class Infoacademica(models.Model):
    idinfoacademica = models.AutoField(primary_key=True)
    institucionprimaria = models.CharField(max_length=45)
    gradocursado = models.BigIntegerField(blank=True,null=True)
    institucionacademica = models.CharField(max_length=45)
    titulobachiller = models.CharField(max_length=45)
    institucion_superior = models.CharField(db_column='institucion superior', max_length=45)  # Field renamed to remove unsuitable characters.
    semestres = models.BigIntegerField(blank=True,null=True)
    titulootorgado = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'infoacademica'


class Modulo(models.Model):
    idmodulo = models.AutoField(primary_key=True)
    nombremod = models.CharField(max_length=45)
    modusu_idmodusu = models.ForeignKey('Modusu', models.DO_NOTHING, db_column='modusu_idmodusu')

    class Meta:
        managed = False
        db_table = 'modulo'


class Modusu(models.Model):
    idmodusu = models.AutoField(primary_key=True)
    privilegio = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'modusu'


class Pagoservicio(models.Model):
    idpagoservicio = models.AutoField(primary_key=True)
    contrato_idcontrato = models.ForeignKey(Contrato, models.DO_NOTHING, db_column='contrato_idcontrato')
    metodopago = models.CharField(max_length=45)
    detalle = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'pagoservicio'


class Personas(models.Model):
    idpersonas = models.AutoField(primary_key=True)
    typersona_idtypersona = models.ForeignKey('Typersona', models.DO_NOTHING, db_column='typersona_idtypersona')
    tpdocumento_idtpdocumento = models.ForeignKey('Tpdocumento', models.DO_NOTHING, db_column='tpdocumento_idtpdocumento')
    numerodocumento = models.BigIntegerField(blank=True,null=True)
    lugarexpedicion = models.CharField(max_length=45)
    genero = models.ForeignKey(Genero, models.DO_NOTHING)
    nombre1 = models.CharField(max_length=45)
    nombre2 = models.CharField(max_length=45)
    apellido1 = models.CharField(max_length=45)
    apellido2 = models.CharField(max_length=45)
    lugarprocedencia = models.CharField(max_length=45)
    nacionalidad = models.CharField(max_length=45)
    departamentoresidencia = models.CharField(max_length=45)
    ciudadresidencia = models.CharField(max_length=45)
    direccionresidencia = models.CharField(max_length=45)
    telefonofijo = models.BigIntegerField(blank=True,null=True)
    telefonomovil = models.BigIntegerField(blank=True,null=True)
    correoelectronico = models.CharField(max_length=45)
    estadocivil = models.ForeignKey(Estadocivil, models.DO_NOTHING)
    cuantoshijos = models.BigIntegerField(blank=True,null=True)
    infoacademica_idinfoacademica = models.ForeignKey(Infoacademica, models.DO_NOTHING, db_column='infoacademica_idinfoacademica')
    profesion = models.CharField(max_length=45)
    observaciones = models.CharField(db_column='Observaciones', max_length=500)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'personas'


class Referencias(models.Model):
    idreferencias = models.AutoField(primary_key=True)
    tiprefer_idtiprefer = models.ForeignKey('Tiprefer', models.DO_NOTHING, db_column='tiprefer_idtiprefer')
    datospersonas = models.ForeignKey(Personas, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'referencias'


class Sectores(models.Model):
    idsectores = models.AutoField(primary_key=True)
    sector = models.CharField(max_length=45)

    class Meta:
        managed = True
        db_table = 'sectores'


class Tipocontra(models.Model):
    idtipocontra = models.AutoField(primary_key=True)
    tipodecontrato = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'tipocontra'


class Tiprefer(models.Model):
    idtiprefer = models.AutoField(primary_key=True)
    detalle = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'tiprefer'


class Tpdocumento(models.Model):
    idtpdocumento = models.AutoField(primary_key=True)
    tipo = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'tpdocumento'


class Typersona(models.Model):
    idtypersona = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=45)
    detalle = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'typersona'


class Usuario(models.Model):
    idusuario = models.AutoField(primary_key=True)
    usuario = models.CharField(max_length=45)
    password = models.CharField(max_length=45)
    difperfil_iddifperfil = models.ForeignKey(Difperfil, models.DO_NOTHING, db_column='difperfil_iddifperfil')
    personas_idpersonas = models.ForeignKey(Personas, models.DO_NOTHING, db_column='personas_idpersonas')

    class Meta:
        managed = False
        db_table = 'usuario'


class Vacantes(models.Model):
    idvacantes = models.AutoField(primary_key=True)
    nombreCompleto = models.CharField(max_length=55)
    nacionalidad = models.CharField(max_length=50, db_column='Nacionalidad')
    correo = models.CharField(max_length=45)
    telefonofijo = models.BigIntegerField(blank=False, null=True)
    profesión = models.CharField(max_length=100)
    empresa = models.ForeignKey(Empresa, models.DO_NOTHING)
    sectores_idsectores = models.ForeignKey(Sectores, models.DO_NOTHING, db_column='sectores_idsectores')
    cargos = models.ForeignKey(Cargos, models.DO_NOTHING, blank=True, null=True)
    experiencia = models.CharField(max_length=45, blank=True, null=True)
    estadovacant_idestadovacant = models.ForeignKey(Estadovacant, models.DO_NOTHING, db_column='estadovacant_idestadovacant', blank=True, null=True)
    contrato = models.ForeignKey(Contrato, models.DO_NOTHING, blank=True, null=True)

    def __str__(self):
        return f'{self.empresa.telefonomovil}'

    class Meta:
        managed = False
        db_table = 'vacantes'

class Postulacion(models.Model):
    nombreCompleto = models.CharField(max_length=55, verbose_name='Nombre del propietario')
    nacionalidad = models.CharField(max_length=50, db_column='Nacionalidad')
    correo = models.EmailField(max_length=45)
    telefonofijo = models.BigIntegerField(blank=False, null=True,verbose_name='Celular')
    profesión = models.CharField(max_length=100)
    experiencia = models.CharField(max_length=100, blank=True, null=True)
    archivo = models.FileField(upload_to='archivosPdf/' ,blank=True, null=True, verbose_name='Hoja de vida')

    class Meta:
        verbose_name_plural = 'Postulacion'


class Blog(models.Model):
    titulo = models.CharField(max_length=100,blank=True,null=True)
    texto=models.CharField(max_length=500,blank=True,null=True)
    articulo=models.CharField(max_length=2000,blank=True,null=True)
    imagen=models.ImageField(upload_to='blog/',default=None)

    class Meta:
        verbose_name_plural='Blogs'

class Ofertas(models.Model):
    titulo = models.CharField(max_length=100,blank=True,null=True)
    requisitos=models.CharField(max_length=500,blank=True,null=True)
    empresaCiudad=models.CharField(max_length=500,blank=True,null=True)
    articulo=models.CharField(max_length=2000,blank=True,null=True)
    horario = models.CharField(max_length=200,blank=True,null=True)
    precio = models.CharField(max_length=100, blank=False, null=True)
    imagen = models.ImageField(upload_to='ofertas/', default=None)

    class Meta:
        verbose_name_plural='Ofertas'

class Servicios(models.Model):
    titulo = models.CharField(max_length=100,blank=True,null=True)
    texto = models.CharField(max_length=1000, blank=True, null=True)
    precio = models.CharField(max_length=100, blank=False, null=True)
    imagen = models.ImageField(upload_to='ofertas/', default=None)

    class Meta:
        verbose_name_plural='Servicios'

class Preguntas(models.Model):
    titulo = models.CharField(max_length=100,blank=True,null=True)
    texto=models.CharField(max_length=1000,blank=True,null=True)

    class Meta:
        verbose_name_plural='Preguntas'

class Cotizacion(models.Model):
    SECTORES = [
        (0, '--'),
        (1, 'Sector comercial'),
        (2, 'Sector educativo'),
        (3, 'Sector salud'),
        (4, 'Sector residencial'),
        (5, 'Sector industrial'),
        (6, 'Sector de servicios'),
    ]
    SERVICIOS = [
        (0, '--'),
        (1, 'Disinfección en baños y cocinas'),
        (2, 'Desinfección en habitaciones y zonas comunes'),
        (3, 'Lavado de loza'),
        (4, 'Lavado de ropa'),
        (5, 'Planchado de ropa'),
        (6, 'Jardinería'),
        (7, 'Aseo y cafetería'),
        (8, 'Aseo en centros comerciales'),
    ]

    nombreCompleto = models.CharField(max_length=55)
    sectores = models.IntegerField(choices=SECTORES, db_column='Sectores', default=None, blank=False, null=True)
    tipoServicio = models.IntegerField(choices=SERVICIOS, db_column='Servicio', default=None, blank=False, null=True)
    ciudad = models.CharField(max_length=20, blank=True, null=True)
    fecha = models.DateTimeField(blank=False, null=True)
    correo = models.EmailField(blank=False, null=True)
    celular = models.BigIntegerField(blank=False, null=True)
    direccion = models.CharField(max_length=50, blank=False, null=True)

    class Meta:
        verbose_name_plural = 'Cotización'


class Pago(models.Model):
    TIPO_TARJETA = [
        (0, 'Tarjeta débito'),
        (1, 'Tarjeta crédito'),
    ]

    tipoTarjeta = models.IntegerField(choices=TIPO_TARJETA, verbose_name='Tipo de tarjeta', db_column='Tipo de tarjeta', default=None, blank=False, null=True)
    nombrePropietario = models.CharField(max_length=40, verbose_name='Nombre del propietario')
    numeroTarjeta = models.BigIntegerField(verbose_name='Número de tarjeta')
    ccv = models.BigIntegerField(verbose_name='CCV')
    fecha = models.DateTimeField(blank=True, null=True, verbose_name='Fecha de expiración')

    class Meta:
        verbose_name_plural = 'Pagos'

