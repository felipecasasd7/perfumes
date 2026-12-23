"""Avisa a la tienda cuando se edita el catálogo desde el administrador."""
from django.db import transaction
from django.db.models.signals import post_delete, post_save
from django.dispatch import receiver

from .models import Categoria, CambioCatalogo, Marca, Perfume, VariantePerfume

MODELOS_VIGILADOS = (Perfume, VariantePerfume, Marca, Categoria)


def _avisar(sender, **kwargs):
    # on_commit: la tienda solo se refresca cuando el cambio ya está guardado.
    transaction.on_commit(CambioCatalogo.registrar)


for _modelo in MODELOS_VIGILADOS:
    post_save.connect(_avisar, sender=_modelo, dispatch_uid=f"live_save_{_modelo.__name__}")
    post_delete.connect(_avisar, sender=_modelo, dispatch_uid=f"live_delete_{_modelo.__name__}")
