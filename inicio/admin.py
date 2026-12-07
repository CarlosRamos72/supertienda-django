from django.contrib import admin

from django.contrib import admin
from .models import Comentario, ConfiguracionTema

admin.site.site_header = "Administración - Supertienda"
admin.site.site_title = "Portal Administrativo Supertienda"
admin.site.index_title = "Panel de Control General"

@admin.register(Comentario)
class ComentarioAdmin(admin.ModelAdmin):
    list_display = ('fecha', 'nombre_autor', 'contenido')
    search_fields = ('nombre', 'contenido')
    list_filter = ('fecha',)
    readonly_fields = ('fecha',)

    @admin.display(description="Autor")
    def nombre_autor(self, obj):
        return obj.nombre if obj.nombre else "Anónimo"

@admin.register(ConfiguracionTema)
class ConfiguracionTemaAdmin(admin.ModelAdmin):
    list_display = ('titulo_sitio', 'titulo_pagina_principal', 'color_primario', 'color_secundario')
