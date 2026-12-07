from django.db import models

from django.db import models
from personas.models import Cliente, Vendedor
from inventario.models import Producto

class Venta(models.Model):
    fecha_hora = models.DateTimeField(auto_now_add=True, verbose_name="Fecha y hora")
    vendedor = models.ForeignKey(Vendedor, on_delete=models.PROTECT, verbose_name="Vendedor")
    cliente = models.ForeignKey(Cliente, on_delete=models.PROTECT, verbose_name="Cliente")

    @property
    def total(self):
        return sum(detalle.subtotal for detalle in self.detalles.all())

    def __str__(self):
        return f"Venta #{self.id} - {self.cliente} ({self.fecha_hora.strftime('%d/%m/%Y %H:%M')})"


class DetalleVenta(models.Model):
    venta = models.ForeignKey(Venta, on_delete=models.PROTECT, related_name='detalles', verbose_name="Venta")
    producto = models.ForeignKey(Producto, on_delete=models.PROTECT, verbose_name="Producto")
    cantidad = models.PositiveIntegerField(default=1, verbose_name="Cantidad")
    precio_actual = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Precio unitario (Q)")

    class Meta:
        verbose_name = "Detalle de venta"
        verbose_name_plural = "Detalles de ventas"

    @property
    def subtotal(self):
        return self.cantidad * self.precio_actual

    def __str__(self):
        return f"{self.producto.nombre} x {self.cantidad}"
