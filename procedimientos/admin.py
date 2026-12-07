from django.contrib import admin

from django.contrib import admin, messages
from django.db.models import ProtectedError
from django.http import HttpResponse
from django.template.loader import get_template
from xhtml2pdf import pisa
from .models import Venta, DetalleVenta

class DetalleVentaInline(admin.TabularInline):
    model = DetalleVenta
    extra = 1
    readonly_fields = ('subtotal_quetzales',)
    fields = ('producto', 'cantidad', 'precio_actual', 'subtotal_quetzales')

    @admin.display(description="Subtotal")
    def subtotal_quetzales(self, obj):
        if obj.id:
            return f"Q {obj.subtotal:,.2f}"
        return "Q 0.00"

@admin.action(description="Imprimir facturas en PDF de las ventas seleccionadas")
def imprimir_facturas_pdf(modeladmin, request, queryset):
    template = get_template('procedimientos/facturas_pdf.html')
    html = template.render({'ventas': queryset})
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'inline; filename="facturas_supertienda.pdf"'
    pisa_status = pisa.CreatePDF(html, dest=response)
    if pisa_status.err:
        return HttpResponse('Error al generar las facturas en PDF', status=500)
    return response

@admin.register(Venta)
class VentaAdmin(admin.ModelAdmin):
    list_display = ('id', 'fecha_hora', 'cliente', 'vendedor', 'total_quetzales')
    search_fields = ('id', 'cliente__nombres', 'cliente__apellidos', 'cliente__dpi', 'vendedor__nombres', 'vendedor__apellidos')
    list_filter = ('fecha_hora', 'vendedor')
    readonly_fields = ('fecha_hora', 'total_quetzales')
    inlines = [DetalleVentaInline]
    actions = [imprimir_facturas_pdf]
    list_per_page = 15

    @admin.display(description="Total Venta")
    def total_quetzales(self, obj):
        return f"Q {obj.total:,.2f}"

    def delete_model(self, request, obj):
        try:
            super().delete_model(request, obj)
        except ProtectedError:
            self.message_user(
                request,
                f"No se puede eliminar la Venta #{obj.id} porque contiene productos registrados en su detalle.",
                level=messages.ERROR
            )

    def delete_queryset(self, request, queryset):
        try:
            super().delete_queryset(request, queryset)
        except ProtectedError:
            self.message_user(
                request,
                "No se pueden eliminar las ventas seleccionadas porque tienen detalles asociados.",
                level=messages.ERROR
            )

"""@admin.register(DetalleVenta)
class DetalleVentaAdmin(admin.ModelAdmin):
    list_display = ('id', 'venta', 'producto', 'cantidad', 'precio_quetzales', 'subtotal_quetzales')
    search_fields = ('venta__id', 'producto__nombre', 'producto__codigo')
    list_filter = ('producto',)

    @admin.display(description="Precio Unitario")
    def precio_quetzales(self, obj):
        return f"Q {obj.precio_actual:,.2f}"

    @admin.display(description="Subtotal")
    def subtotal_quetzales(self, obj):
        return f"Q {obj.subtotal:,.2f}"
"""
