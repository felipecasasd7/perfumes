from django.db import migrations


def crear_catalogo(apps, schema_editor):
    Categoria = apps.get_model("perfumes", "Categoria")
    Marca = apps.get_model("perfumes", "Marca")
    Perfume = apps.get_model("perfumes", "Perfume")

    categorias = {}
    for orden, nombre in enumerate([
        "Perfumes para hombre",
        "Perfumes para mujer",
        "Perfumes unisex",
        "Perfumería árabe",
        "Perfumería de diseñador",
        "Perfumería de nicho",
    ], start=1):
        categorias[nombre] = Categoria.objects.get_or_create(nombre=nombre, defaults={"orden": orden})[0]

    marcas = [
        "Dior", "Chanel", "Versace", "Jean Paul Gaultier", "Yves Saint Laurent",
        "Paco Rabanne", "Carolina Herrera", "Giorgio Armani", "Lattafa", "Armaf",
        "Afnan", "Rasasi", "Creed", "Tom Ford", "Givenchy", "Valentino",
        "Rabanne", "Lancôme", "Prada", "Maison Francis Kurkdjian", "Louis Vuitton", "Giardini di Toscana",
    ]
    marcas_creadas = {nombre.lower(): Marca.objects.get_or_create(nombre=nombre)[0] for nombre in marcas}

    for perfume in Perfume.objects.all():
        marca = marcas_creadas.get((perfume.marca or "").strip().lower())
        if marca:
            perfume.marca_catalogo = marca
        categoria_nombre = {"hombre": "Perfumes para hombre", "mujer": "Perfumes para mujer", "unisex": "Perfumes unisex"}.get(perfume.genero)
        if categoria_nombre:
            perfume.categoria = categorias[categoria_nombre]
        perfume.save(update_fields=["marca_catalogo", "categoria"])


def revertir_catalogo(apps, schema_editor):
    Categoria = apps.get_model("perfumes", "Categoria")
    Marca = apps.get_model("perfumes", "Marca")
    Categoria.objects.filter(nombre__in=["Perfumes para hombre", "Perfumes para mujer", "Perfumes unisex", "Perfumería árabe", "Perfumería de diseñador", "Perfumería de nicho"]).delete()
    Marca.objects.filter(nombre__in=["Dior", "Chanel", "Versace", "Jean Paul Gaultier", "Yves Saint Laurent", "Paco Rabanne", "Carolina Herrera", "Giorgio Armani", "Lattafa", "Armaf", "Afnan", "Rasasi", "Creed", "Tom Ford", "Givenchy", "Valentino"]).delete()


class Migration(migrations.Migration):
    dependencies = [("perfumes", "0002_catalogo_marcas_categorias_imagenes")]
    operations = [migrations.RunPython(crear_catalogo, revertir_catalogo)]
