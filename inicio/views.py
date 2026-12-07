from django.shortcuts import render

from django.shortcuts import render, redirect
from django.db.models import Q
from inventario.models import Producto
from .models import Comentario, ConfiguracionTema

def obtener_tema():
    tema = ConfiguracionTema.objects.first()
    if not tema:
        tema = ConfiguracionTema(
            titulo_sitio="Supertienda",
            titulo_pagina_principal="Bienvenido a Supertienda",
            color_primario="#1b4332",
            color_secundario="#2d6a4f",
            color_acento="#40916c",
            color_fondo="#f4f9f5"
        )
    return tema

# 1. Página Principal
def pagina_principal(request):
    productos_destacados = Producto.objects.filter(activo=True)[:4]
    return render(request, 'inicio/index.html', {
        'tema': obtener_tema(),
        'productos_destacados': productos_destacados
    })

# 2. Catálogo de Productos con Barra de Búsqueda
def catalogo_productos(request):
    busqueda = request.GET.get('q', '').strip()
    productos = Producto.objects.filter(activo=True)

    if busqueda:
        productos = productos.filter(
            Q(nombre__icontains=busqueda) |
            Q(marca__icontains=busqueda) |
            Q(codigo__icontains=busqueda) |
            Q(presentacion__icontains=busqueda)
        )

    return render(request, 'inicio/productos.html', {
        'tema': obtener_tema(),
        'productos': productos,
        'busqueda': busqueda
    })

# 3. Página Acerca de
def acerca_de(request):
    return render(request, 'inicio/acerca_de.html', {
        'tema': obtener_tema()
    })

# 4. Página de Comentarios
def comentarios(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre', '').strip()
        contenido = request.POST.get('contenido', '').strip()
        if contenido:
            Comentario.objects.create(
                nombre=nombre if nombre else None,
                contenido=contenido
            )
            return redirect('comentarios')

    lista_comentarios = Comentario.objects.all().order_by('-fecha')
    return render(request, 'inicio/comentarios.html', {
        'tema': obtener_tema(),
        'comentarios': lista_comentarios
    })
