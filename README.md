# EcoReporta

Sistema ciudadano de monitoreo de recolección de residuos desarrollado para la materia Bases de Datos I.

## Descripción

EcoReporta es una aplicación móvil desarrollada en Python y Kivy que permite registrar incidencias relacionadas con el servicio de recolección de residuos en Santa Cruz de la Sierra.

Los reportes son almacenados en una base de datos PostgreSQL utilizando Supabase como plataforma en la nube.

## Características

* Registro de reportes ciudadanos.
* Selección de zona.
* Obtención de coordenadas GPS.
* Observaciones opcionales.
* Almacenamiento en Supabase.
* Fecha y hora registradas automáticamente.
* Consultas SQL para análisis posterior.

## Tecnologías Utilizadas

* Python 3.11
* Kivy 2.3.1
* PostgreSQL
* Supabase
* Plyer
* Geopy
* Buildozer

## Modelo de Datos

Entidades principales:

* Zona
* Ubicación
* Reporte

Relaciones:

* Una Zona tiene muchas Ubicaciones.
* Una Ubicación tiene muchos Reportes.

## Estructura del Proyecto

assets/
controllers/
services/
utils/
views/
widgets/

## Instalación

Crear entorno virtual:

python3.11 -m venv venv

Activar entorno:

source venv/bin/activate

Instalar dependencias:

pip install -r requirements.txt

Ejecutar:

python main.py

# Capturas

## Pantalla Principal

![Pantalla Principal](assets/images/apk.jpg)

## Base de Datos

![Supabase](assets/images/tablas.png)

## Modelo Entidad Relación

![MER](assets/images/modeloEntidadRelacion.png)

## Autor

Milton
Universidad Autónoma Gabriel René Moreno
Bases de Datos I
2026
