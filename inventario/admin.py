from django.contrib import admin

from django.contrib import admin, messages
from django.db.models import ProtectedError
from django.http import HttpResponse
from django.template.loader import get_template
from xhtml2pdf import pisa
from .models import Producto

@admin.action(description="Imprimir ficha de productos seleccionados en PDF")
def imprimir_productos_pdf(modeladmin, request, queryset):
    template = get_template('inventario/productos_pdf.html')
    html = template.render({'productos': queryset})
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'inline; filename="catalogo_productos.pdf"'
    pisa_status = pisa.CreatePDF(html, dest=response)
    if pisa_status.err:
        return HttpResponse('Error al generar el PDF de productos', status=500)
    return response

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'nombre', 'marca', 'presentacion', 'costo_quetzales', 'precio_quetzales', 'activo')
    search_fields = ('codigo', 'nombre', 'marca')
    list_filter = ('marca', 'presentacion', 'activo')
    actions = [imprimir_productos_pdf]
    list_per_page = 15

    @admin.display(description="Costo de compra")
    def costo_quetzales(self, obj):
        return f"Q {obj.costo_compra:,.2f}"

    @admin.display(description="Precio de venta")
    def precio_quetzales(self, obj):
        return f"Q {obj.precio_venta:,.2f}"

    def delete_model(self, request, obj):
        try:
            super().delete_model(request, obj)
        except ProtectedError:
            self.message_user(
                request,
                f"No se puede eliminar el producto '{obj.nombre}' porque ya forma parte de una o más ventas.",
                level=messages.ERROR
            )

    def delete_queryset(self, request, queryset):
        try:
            super().delete_queryset(request, queryset)
        except ProtectedError:
            self.message_user(
                request,
                "No se pueden eliminar los productos seleccionados porque están vinculados a ventas.",
                level=messages.ERROR
            )
