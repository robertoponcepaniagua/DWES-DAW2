from django.urls import path

from . import views

urlpatterns = [
    path("", views.portada, name="portada"),
    path("listado/", views.listado, name="listado"),
    path("buscar/", views.buscar, name="buscar"),
    path("<int:pk>/", views.detalle, name="detalle"),
    path("<int:pk>/plato/", views.plato, name="plato"),
    path("sugerir/", views.sugerir, name="sugerir"),
    path("barrio/", views.elegir_barrio, name="elegir_barrio"),
]