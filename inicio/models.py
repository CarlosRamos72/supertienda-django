from django.db import models

from django.db import models

class Comentario(models.Model):
    fecha = models.DateTimeField(auto_now_add=True, verbose_name="Fecha")
    nombre = models.CharField(max_length=100, blank=True, null=True, verbose_name="Nombre (Opcional)")
    contenido = models.TextField(verbose_name="Contenido")

    def __str__(self):
        autor = self.nombre if self.nombre else "Anónimo"
        return f"Comentario de {autor} ({self.fecha.strftime('%d/%m/%Y')})"


class ConfiguracionTema(models.Model):
    titulo_sitio = models.CharField(max_length=100, default="Supertienda", verbose_name="Título del sitio")
    titulo_pagina_principal = models.CharField(max_length=150, default="Bienvenido a Supertienda", verbose_name="Título de página principal")
    color_primario = models.CharField(max_length=7, default="#1b4332", verbose_name="Color primario (Hex)")
    color_secundario = models.CharField(max_length=7, default="#2d6a4f", verbose_name="Color secundario (Hex)")
    color_acento = models.CharField(max_length=7, default="#40916c", verbose_name="Color de acento (Hex)")
    color_fondo = models.CharField(max_length=7, default="#f4f9f5", verbose_name="Color de fondo (Hex)")

    class Meta:
        verbose_name = "Configuración Visual"
        verbose_name_plural = "Configuración Visual"

    def __str__(self):
        return f"Tema: {self.titulo_sitio}"
