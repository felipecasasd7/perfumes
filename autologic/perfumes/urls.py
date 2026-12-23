from django.urls import path
from . import views

app_name = "perfumes"
urlpatterns = [
    path("", views.catalogo, name="catalogo"),
    path("perfume/<int:pk>/", views.detalle_perfume, name="detalle"),
    path("api/version/", views.version_catalogo, name="version"),
    path("mi-pedido/", views.pedido, name="pedido"),
]
