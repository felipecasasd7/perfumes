from django.db import migrations, models
import django.core.validators

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="Perfume",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("nombre", models.CharField(max_length=160)),
                ("marca", models.CharField(max_length=120)),
                ("descripcion", models.TextField(blank=True)),
                ("genero", models.CharField(choices=[("hombre", "Hombre"), ("mujer", "Mujer"), ("unisex", "Unisex")], max_length=10)),
                ("familia", models.CharField(choices=[("citrico", "Cítrico"), ("amaderado", "Amaderado"), ("floral", "Floral"), ("oriental", "Oriental"), ("acuatica", "Acuática"), ("frutal", "Frutal"), ("fresco", "Fresco"), ("especiado", "Especiado"), ("dulce", "Dulce"), ("aromatico", "Aromático"), ("chipre", "Chipre"), ("gourmand", "Gourmand")], max_length=15)),
                ("concentracion", models.CharField(blank=True, help_text="Ej. Eau de Parfum", max_length=60)),
                ("notas_salida", models.CharField(blank=True, max_length=250)),
                ("notas_corazon", models.CharField(blank=True, max_length=250)),
                ("notas_fondo", models.CharField(blank=True, max_length=250)),
                ("precio", models.DecimalField(decimal_places=2, max_digits=10, validators=[django.core.validators.MinValueValidator(0)])),
                ("tamano_ml", models.PositiveSmallIntegerField(default=100)),
                ("imagen_url", models.URLField(blank=True)),
                ("destacado", models.BooleanField(default=False)),
                ("disponible", models.BooleanField(default=True)),
                ("stock", models.PositiveIntegerField(default=0)),
                ("creado", models.DateTimeField(auto_now_add=True)),
            ],
            options={"verbose_name": "perfume", "verbose_name_plural": "perfumes", "ordering": ["-destacado", "marca", "nombre"]},
        ),
    ]
