from django.db import migrations, models
import django.core.validators
import django.db.models.deletion


class Migration(migrations.Migration):
    dependencies = [("perfumes", "0004_alter_categoria_imagen_alter_marca_imagen_and_more")]
    operations = [
        migrations.AddField(
            model_name="perfume",
            name="tipo_producto",
            field=models.CharField(choices=[("original", "Original"), ("replica", "Réplica"), ("catalogo", "Catálogo")], default="original", max_length=12, verbose_name="tipo de producto"),
        ),
        migrations.CreateModel(
            name="VariantePerfume",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("presentacion", models.CharField(choices=[("decant", "Decant"), ("frasco", "Frasco completo"), ("tester", "Tester")], default="frasco", max_length=10)),
                ("mililitros", models.PositiveSmallIntegerField()),
                ("precio", models.DecimalField(decimal_places=2, max_digits=10, validators=[django.core.validators.MinValueValidator(0)])),
                ("stock", models.PositiveIntegerField(default=0)),
                ("disponible", models.BooleanField(default=True)),
                ("imagen", models.ImageField(blank=True, null=True, upload_to="variantes_perfumes/")),
                ("perfume", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="variantes", to="perfumes.perfume")),
            ],
            options={"ordering": ["mililitros", "presentacion"], "verbose_name": "presentación y precio", "verbose_name_plural": "presentaciones y precios"},
        ),
        migrations.AddConstraint(
            model_name="varianteperfume",
            constraint=models.UniqueConstraint(fields=("perfume", "presentacion", "mililitros"), name="variante_unica_por_perfume_presentacion_ml"),
        ),
    ]
