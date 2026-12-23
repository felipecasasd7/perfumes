from django.db import migrations, models


def crear_fila_inicial(apps, schema_editor):
    CambioCatalogo = apps.get_model("perfumes", "CambioCatalogo")
    CambioCatalogo.objects.get_or_create(pk=1, defaults={"version": 1})


class Migration(migrations.Migration):
    dependencies = [("perfumes", "0005_tipos_y_presentaciones_decant")]
    operations = [
        migrations.CreateModel(
            name="CambioCatalogo",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("version", models.PositiveBigIntegerField(default=0)),
                ("actualizado", models.DateTimeField(auto_now=True)),
            ],
            options={"verbose_name": "cambio de catálogo", "verbose_name_plural": "cambios de catálogo"},
        ),
        migrations.RunPython(crear_fila_inicial, migrations.RunPython.noop),
    ]
