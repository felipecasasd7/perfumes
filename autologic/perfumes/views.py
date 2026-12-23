from django.http import JsonResponse
from django.shortcuts import render, get_object_or_404
from django.views.decorators.cache import never_cache
from .models import Categoria, Marca, Perfume, VariantePerfume, CambioCatalogo


@never_cache
def version_catalogo(request):
    """Número que sube cada vez que se edita algo desde el administrador.

    La tienda lo consulta cada pocos segundos y, si cambió, vuelve a pintar
    las zonas afectadas sin recargar la página (ver static/perfumes/live.js).
    """
    return JsonResponse({"version": CambioCatalogo.version_actual()})


def catalogo(request):
    perfumes = Perfume.objects.filter(disponible=True)
    genero = request.GET.get("genero", "")
    familia = request.GET.get("familia", "")
    categoria = request.GET.get("categoria", "")
    marca = request.GET.get("marca", "")
    tipo_producto = request.GET.get("tipo", "")
    if genero in {"hombre", "mujer", "unisex"}:
        perfumes = perfumes.filter(genero=genero)
    if familia and familia in dict(Perfume.FAMILIAS):
        perfumes = perfumes.filter(familia=familia)
    if categoria.isdigit():
        perfumes = perfumes.filter(categoria_id=int(categoria))
    if marca.isdigit():
        perfumes = perfumes.filter(marca_catalogo_id=int(marca))
    if tipo_producto in dict(Perfume.TIPO_PRODUCTO):
        perfumes = perfumes.filter(tipo_producto=tipo_producto)
    return render(request, "perfumes/catalogo.html", {
        "perfumes": perfumes,
        "destacados": Perfume.objects.filter(disponible=True, destacado=True)[:4],
        "generos": Perfume.GENERO,
        "familias": Perfume.FAMILIAS,
        "categorias": Categoria.objects.filter(activa=True).prefetch_related("perfumes"),
        "marcas": Marca.objects.filter(activa=True).prefetch_related("perfumes"),
        "genero_actual": genero,
        "familia_actual": familia,
        "categoria_actual": categoria,
        "marca_actual": marca,
        "tipo_actual": tipo_producto,
        "tipos_producto": Perfume.TIPO_PRODUCTO,
        "version_catalogo": CambioCatalogo.version_actual(),
    })


def detalle_perfume(request, pk):
    perfume = get_object_or_404(Perfume.objects.select_related("marca_catalogo", "categoria"), pk=pk, disponible=True)
    variantes = perfume.variantes.filter(disponible=True)
    relacionados = (
        Perfume.objects.filter(disponible=True)
        .exclude(pk=perfume.pk)
        .filter(marca=perfume.marca)[:4]
    )
    if relacionados.count() < 4:
        relacionados = Perfume.objects.filter(disponible=True).exclude(pk=perfume.pk).filter(
            genero=perfume.genero
        )[:4]
    return render(request, "perfumes/detalle.html", {
        "perfume": perfume,
        "variantes": variantes,
        "relacionados": relacionados,
        "version_catalogo": CambioCatalogo.version_actual(),
    })


def pedido(request):
    """Página del carrito y datos para enviar el pedido por WhatsApp."""
    import os
    import re
    numero_whatsapp = re.sub(r"\\D", "", os.getenv("WHATSAPP_NUMBER", ""))
    return render(request, "perfumes/pedido.html", {
        "whatsapp_number": numero_whatsapp,
        "version_catalogo": CambioCatalogo.version_actual(),
    })
