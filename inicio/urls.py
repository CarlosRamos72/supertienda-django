from django.urls import path
from . import views

urlpatterns = [
    path('', views.pagina_principal, name='inicio'),
    path('productos/', views.catalogo_productos, name='productos'),
    path('acerca-de/', views.acerca_de, name='acerca_de'),
    path('comentarios/', views.comentarios, name='comentarios'),
]
