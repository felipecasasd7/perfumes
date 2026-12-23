# Jean Paul Parfums

Tienda Django de perfumería con catálogo de fragancias para hombre, mujer y unisex, filtros por familia olfativa, marcas y presentaciones. La moneda de referencia es COP.

## Puesta en marcha

1. Entra en `autologic/` y crea/activa un entorno virtual.
2. Instala dependencias: `pip install -r requirements.txt`.
3. Copia `.env.example` como `.env` (en local puedes dejarlo tal cual).
4. Ejecuta `python manage.py migrate`.
5. Crea el administrador con `python manage.py createsuperuser`.
6. Inicia el servidor con `python manage.py runserver` y abre `http://127.0.0.1:8000/`.
7. Administra perfumes, marcas, categorías y presentaciones desde `http://127.0.0.1:8000/admin/`.

## Edición en tiempo real

Todo lo que se edita en `/admin/` (perfumes, precios, presentaciones, marcas, secciones) aparece en la tienda **sin recargar la página**: cada pocos segundos la tienda consulta `/api/version/` y, si hubo cambios, repinta los destacados, el catálogo, las marcas y la ficha de detalle respetando los filtros activos. El panel incluye el acceso directo «Ver tienda en vivo» para abrirla en otra pestaña mientras editas.

El contador de cambios vive en la base de datos (modelo `CambioCatalogo`, actualizado por señales en `perfumes/signals.py`), así que funciona igual con varios procesos.

## Dominio propio

Un dominio (por ejemplo `jeanpaulparfums.com`) se compra en un registrador y se apunta (DNS) al servidor donde corre la tienda; eso no se puede hacer desde el código. Lo que sí queda listo en el proyecto es la configuración:

1. En el servidor, en `autologic/.env`:
   ```
   DOMINIO=jeanpaulparfums.com,www.jeanpaulparfums.com
   DEBUG=0
   SECRET_KEY=una-clave-larga-y-propia
   ```
2. `python manage.py migrate` y `python manage.py collectstatic`.
3. Sirve la app con gunicorn/uvicorn detrás de nginx (o un hosting con HTTPS) y publica `staticfiles/` y `media/` desde el servidor web.

## Catálogo inicial

Para cargar las referencias iniciales, ejecuta `python manage.py cargar_catalogo_inicial`. El comando puede volver a ejecutarse sin duplicar los registros. Revisa precios, stock, fotografías y derechos de uso antes de publicar el catálogo comercialmente.


## Pedidos por WhatsApp

La tienda incluye un carrito de compras en la ruta `/mi-pedido/`. El cliente agrega una presentación desde el detalle de cada perfume, revisa cantidades y total, completa sus datos y envía el resumen a WhatsApp.

Para activar el envío, configura en el archivo `.env` (ubicado junto a `manage.py`) el número de WhatsApp de la tienda en formato internacional, sin `+`, espacios ni guiones. Para Colombia, por ejemplo:

```env
WHATSAPP_NUMBER=573001234567
```

Cambia el ejemplo por el número real de la tienda. El carrito se conserva en el navegador del cliente mediante `localStorage`; el pedido se confirma directamente en la conversación de WhatsApp. No se realiza cobro en línea ni se descuenta inventario automáticamente.
