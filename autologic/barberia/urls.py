from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

admin.site.site_header = "JEAN PAUL PARFUMS · ADMINISTRACIÓN"
admin.site.site_title = "Jean Paul Parfums"
admin.site.index_title = "Gestión de fragancias"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("perfumes.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
