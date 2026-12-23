import json
from decimal import Decimal
from pathlib import Path
from django.core.management.base import BaseCommand
from perfumes.models import Perfume

class Command(BaseCommand):
    help = "Carga o actualiza los 16 perfumes iniciales de Jean Paul L'essenza."

    def handle(self, *args, **options):
        data_path = Path(__file__).resolve().parents[2] / "data" / "catalogo_inicial.json"
        records = json.loads(data_path.read_text(encoding="utf-8"))
        created = updated = 0
        for item in records:
            defaults = dict(item)
            defaults["precio"] = Decimal(str(defaults["precio"]))
            defaults.setdefault("stock", 0)
            defaults.setdefault("disponible", True)
            obj, was_created = Perfume.objects.update_or_create(
                marca=defaults["marca"],
                nombre=defaults["nombre"],
                defaults=defaults,
            )
            created += int(was_created)
            updated += int(not was_created)
        self.stdout.write(self.style.SUCCESS(
            f"Catálogo cargado: {created} nuevos, {updated} actualizados. Total del lote: {len(records)}."
        ))
        self.stdout.write("Precios de referencia en COP: revisa y ajusta los importes con tus proveedores.")
