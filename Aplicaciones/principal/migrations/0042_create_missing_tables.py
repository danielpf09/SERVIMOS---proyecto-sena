from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('principal', '0041_alter_ciudad_options_alter_departamento_options_and_more'),
    ]

    operations = [
        migrations.RunSQL(
            # Crear tablas que eran managed=False y no existen en SQLite
            sql="""
                CREATE TABLE IF NOT EXISTS sectores (
                    idsectores INTEGER PRIMARY KEY AUTOINCREMENT,
                    sector VARCHAR(45) NOT NULL
                );
                CREATE TABLE IF NOT EXISTS ciudad (
                    idciudad INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre VARCHAR(45) NOT NULL
                );
                CREATE TABLE IF NOT EXISTS departamento (
                    iddepartamento INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre VARCHAR(45) NOT NULL
                );
                CREATE TABLE IF NOT EXISTS empresa (
                    idempresa INTEGER PRIMARY KEY AUTOINCREMENT,
                    departamento_id INTEGER NOT NULL REFERENCES departamento(iddepartamento),
                    ciudad_id INTEGER NOT NULL REFERENCES ciudad(idciudad),
                    direccion VARCHAR(45) NOT NULL,
                    NIT VARCHAR(45) NOT NULL,
                    telefonofijo BIGINT NULL,
                    telefonomovil BIGINT NULL,
                    correo VARCHAR(45) NOT NULL
                );
            """,
            # Reverse: eliminar las tablas si se revierte
            reverse_sql="""
                DROP TABLE IF EXISTS empresa;
                DROP TABLE IF EXISTS departamento;
                DROP TABLE IF EXISTS ciudad;
                DROP TABLE IF EXISTS sectores;
            """
        ),
    ]
