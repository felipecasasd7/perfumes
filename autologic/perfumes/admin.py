from django.contrib import admin
from .models import Categoria, Marca, Perfume, VariantePerfume


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ("nombre", "orden", "activa")
    list_editable = ("orden", "activa")
    search_fields = ("nombre", "descripcion")
    ordering = ("orden", "nombre")


@admin.register(Marca)
class MarcaAdmin(admin.ModelAdmin):
    list_display = ("nombre", "activa", "cantidad_perfumes")
    list_editable = ("activa",)
    search_fields = ("nombre", "descripcion")

    @admin.display(description="Perfumes")
    def cantidad_perfumes(self, obj):
        return obj.perfumes.count()


class VarianteInline(admin.TabularInline):
    model = VariantePerfume
    extra = 1
    fields = ("presentacion", "mililitros", "precio", "stock", "disponible", "imagen")


@admin.register(Perfume)
class PerfumeAdmin(admin.ModelAdmin):
    list_display = ("nombre", "marca", "tipo_producto", "genero", "familia", "precio", "destacado", "disponible")
    list_filter = ("tipo_producto", "genero", "familia", "categoria", "marca_catalogo", "destacado", "disponible")
    search_fields = ("nombre", "marca", "marca_catalogo__nombre", "descripcion", "notas_salida", "notas_corazon", "notas_fondo")
    list_editable = ("precio", "destacado", "disponible")
    autocomplete_fields = ("marca_catalogo", "categoria")
    inlines = [VarianteInline]
    fieldsets = (
        ("Identificación", {"fields": ("nombre", "marca", "marca_catalogo", "tipo_producto", "categoria", "genero", "familia", "descripcion")}),
        ("Perfil olfativo", {"fields": ("concentracion", "notas_salida", "notas_corazon", "notas_fondo")}),
        ("Fotografía", {"fields": ("imagen", "imagen_url")}),
        ("Precio base e inventario", {"fields": ("precio", "tamano_ml", "stock", "destacado", "disponible")}),
    )


@admin.register(VariantePerfume)
class VariantePerfumeAdmin(admin.ModelAdmin):
    list_display = ("perfume", "presentacion", "mililitros", "precio", "stock", "disponible")
    list_filter = ("presentacion", "disponible")
    search_fields = ("perfume__nombre", "perfume__marca")
    autocomplete_fields = ("perfume",)
