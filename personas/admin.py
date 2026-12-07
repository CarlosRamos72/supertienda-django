from django.contrib import admin

from django.contrib import admin, messages
from django.db.models import ProtectedError
from .models import Cliente, Vendedor

class BasePersonaAdmin(admin.ModelAdmin):
    list_display = ('dpi', 'nombres', 'apellidos', 'telefonos', 'email', 'direccion', 'activo')
    search_fields = ('dpi', 'nombres', 'apellidos', 'email')
    list_filter = ('activo',)
    list_per_page = 15

    def delete_model(self, request, obj):
        try:
            super().delete_model(request, obj)
        except ProtectedError:
            self.message_user(
                request,
                f"No se puede eliminar a '{obj}' porque tiene ventas registradas en el sistema.",
                level=messages.ERROR
            )

    def delete_queryset(self, request, queryset):
        try:
            super().delete_queryset(request, queryset)
        except ProtectedError:
            self.message_user(
                request,
                "No se pueden eliminar los registros seleccionados porque están relacionados con ventas existentes.",
                level=messages.ERROR
            )

admin.site.register(Cliente, BasePersonaAdmin)
admin.site.register(Vendedor, BasePersonaAdmin)
