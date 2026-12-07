from django.db import models

from django.db import models

class Cliente(models.Model):
    dpi = models.CharField(max_length=13, unique=True, verbose_name="DPI (13 dígitos)")
    nombres = models.CharField(max_length=100, verbose_name="Nombres")
    apellidos = models.CharField(max_length=100, verbose_name="Apellidos")
    telefonos = models.CharField(max_length=50, verbose_name="Teléfonos")
    email = models.EmailField(verbose_name="Correo Electrónico")
    direccion = models.TextField(verbose_name="Dirección")
    activo = models.BooleanField(default=True, verbose_name="Activo")

    def __str__(self):
        return f"{self.dpi} - {self.nombres} {self.apellidos}"


class Vendedor(models.Model):
    dpi = models.CharField(max_length=13, unique=True, verbose_name="DPI (13 dígitos)")
    nombres = models.CharField(max_length=100, verbose_name="Nombres")
    apellidos = models.CharField(max_length=100, verbose_name="Apellidos")
    telefonos = models.CharField(max_length=50, verbose_name="Teléfonos")
    email = models.EmailField(verbose_name="Correo Electrónico")
    direccion = models.TextField(verbose_name="Dirección")
    activo = models.BooleanField(default=True, verbose_name="Activo")

    class Meta:
        verbose_name_plural = "Vendedores"

    def __str__(self):
        return f"{self.nombres} {self.apellidos} ({self.dpi})"
