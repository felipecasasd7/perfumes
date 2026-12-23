from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):
    dependencies = [("perfumes", "0001_initial")]
    operations = [
        migrations.CreateModel(name="Categoria", fields=[("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")), ("nombre", models.CharField(max_length=120, unique=True)), ("descripcion", models.TextField(blank=True)), ("imagen", models.ImageField(blank=True, null=True, upload_to="categorias/")), ("activa", models.BooleanField(default=True)), ("orden", models.PositiveSmallIntegerField(default=0))], options={"ordering": ["orden", "nombre"], "verbose_name": "sección de perfumes", "verbose_name_plural": "secciones de perfumes"}),
        migrations.CreateModel(name="Marca", fields=[("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")), ("nombre", models.CharField(max_length=120, unique=True)), ("descripcion", models.TextField(blank=True)), ("imagen", models.ImageField(blank=True, null=True, upload_to="marcas/")), ("activa", models.BooleanField(default=True))], options={"ordering": ["nombre"], "verbose_name": "marca", "verbose_name_plural": "marcas"}),
        migrations.AddField(model_name="perfume", name="imagen", field=models.ImageField(blank=True, null=True, upload_to="perfumes/")),
        migrations.AddField(model_name="perfume", name="marca_catalogo", field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="perfumes", to="perfumes.marca")),
        migrations.AddField(model_name="perfume", name="categoria", field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="perfumes", to="perfumes.categoria")),
    ]
