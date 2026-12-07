from django.db import models

from django.db import models

class Producto(models.Model):
    codigo = models.CharField(max_length=50, unique=True, verbose_name="Código")
    nombre = models.CharField(max_length=100, verbose_name="Nombre")
    marca = models.CharField(max_length=100, verbose_name="Marca")
    presentacion = models.CharField(max_length=100, verbose_name="Presentación")
    costo_compra = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Costo de compra (Q)")
    precio_venta = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Precio de venta (Q)")
    activo = models.BooleanField(default=True, verbose_name="Activo")
    imagen = models.ImageField(upload_to='productos/', null=True, blank=True, verbose_name="Imagen")

    def __str__(self):
        return f"{self.codigo} - {self.nombre} ({self.marca})"
