from django.db import DatabaseError, models
from django.core.validators import MinValueValidator

class Marca(models.Model):
    nombre = models.CharField(max_length=120, unique=True)
    descripcion = models.TextField(blank=True)
    imagen = models.ImageField(upload_to="marcas/", blank=True, null=True, help_text="Logotipo opcional.")
    activa = models.BooleanField(default=True)
    class Meta:
        ordering = ["nombre"]
        verbose_name = "marca"
        verbose_name_plural = "marcas"
    def __str__(self): return self.nombre

class Categoria(models.Model):
    nombre = models.CharField(max_length=120, unique=True)
    descripcion = models.TextField(blank=True)
    imagen = models.ImageField(upload_to="categorias/", blank=True, null=True, help_text="Imagen de portada de la sección.")
    activa = models.BooleanField(default=True)
    orden = models.PositiveSmallIntegerField(default=0)
    class Meta:
        ordering = ["orden", "nombre"]
        verbose_name = "sección de perfumes"
        verbose_name_plural = "secciones de perfumes"
    def __str__(self): return self.nombre

class Perfume(models.Model):
    GENERO = [("hombre", "Hombre"), ("mujer", "Mujer"), ("unisex", "Unisex")]
    TIPO_PRODUCTO = [("original", "Original"), ("replica", "Réplica"), ("catalogo", "Catálogo")]
    FAMILIAS = [("citrico", "Cítrico"), ("amaderado", "Amaderado"), ("floral", "Floral"), ("oriental", "Oriental"), ("acuatica", "Acuática"), ("frutal", "Frutal"), ("fresco", "Fresco"), ("especiado", "Especiado"), ("dulce", "Dulce"), ("aromatico", "Aromático"), ("chipre", "Chipre"), ("gourmand", "Gourmand")]
    nombre = models.CharField(max_length=160)
    marca = models.CharField(max_length=120)
    marca_catalogo = models.ForeignKey(Marca, on_delete=models.SET_NULL, blank=True, null=True, related_name="perfumes")
    categoria = models.ForeignKey(Categoria, on_delete=models.SET_NULL, blank=True, null=True, related_name="perfumes")
    descripcion = models.TextField(blank=True)
    genero = models.CharField(max_length=10, choices=GENERO)
    familia = models.CharField(max_length=15, choices=FAMILIAS)
    tipo_producto = models.CharField(max_length=12, choices=TIPO_PRODUCTO, default="original", verbose_name="tipo de producto")
    concentracion = models.CharField(max_length=60, blank=True, help_text="Ej. Eau de Parfum")
    notas_salida = models.CharField(max_length=250, blank=True)
    notas_corazon = models.CharField(max_length=250, blank=True)
    notas_fondo = models.CharField(max_length=250, blank=True)
    precio = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    tamano_ml = models.PositiveSmallIntegerField(default=100)
    imagen = models.ImageField(upload_to="perfumes/", blank=True, null=True, help_text="Sube aquí la fotografía del perfume.")
    imagen_url = models.URLField(blank=True, help_text="Alternativa: URL de imagen externa.")
    destacado = models.BooleanField(default=False)
    disponible = models.BooleanField(default=True)
    stock = models.PositiveIntegerField(default=0)
    creado = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ["-destacado", "marca", "nombre"]
        verbose_name = "perfume"
        verbose_name_plural = "perfumes"
    def __str__(self): return f"{self.marca} - {self.nombre}"
    @property
    def imagen_catalogo(self): return self.imagen.url if self.imagen else self.imagen_url


class VariantePerfume(models.Model):
    PRESENTACION = [
        ("decant", "Decant"),
        ("frasco", "Frasco completo"),
        ("tester", "Tester"),
    ]
    perfume = models.ForeignKey(Perfume, on_delete=models.CASCADE, related_name="variantes")
    presentacion = models.CharField(max_length=10, choices=PRESENTACION, default="frasco")
    mililitros = models.PositiveSmallIntegerField()
    precio = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    stock = models.PositiveIntegerField(default=0)
    disponible = models.BooleanField(default=True)
    imagen = models.ImageField(upload_to="variantes_perfumes/", blank=True, null=True)

    class Meta:
        ordering = ["mililitros", "presentacion"]
        verbose_name = "presentación y precio"
        verbose_name_plural = "presentaciones y precios"
        constraints = [
            models.UniqueConstraint(fields=["perfume", "presentacion", "mililitros"], name="variante_unica_por_perfume_presentacion_ml")
        ]

    def __str__(self):
        return f"{self.perfume} · {self.mililitros} ml · {self.get_presentacion_display()}"


class CambioCatalogo(models.Model):
    """Fila única con un contador que sube con cada edición del catálogo.

    Vive en la base de datos (no en memoria) para que funcione igual con
    varios procesos/servidores detrás del dominio.
    """
    version = models.PositiveBigIntegerField(default=0)
    actualizado = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "cambio de catálogo"
        verbose_name_plural = "cambios de catálogo"

    @classmethod
    def version_actual(cls):
        try:
            return cls.objects.values_list("version", flat=True).first() or 0
        except DatabaseError:  # tabla aún sin crear: falta `manage.py migrate`
            return 0

    @classmethod
    def registrar(cls):
        from django.db.models import F
        try:
            actualizadas = cls.objects.filter(pk=1).update(version=F("version") + 1)
            if not actualizadas:
                cls.objects.get_or_create(pk=1, defaults={"version": 1})
        except DatabaseError:  # tabla aún sin crear: falta `manage.py migrate`
            pass
