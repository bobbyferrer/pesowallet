# wallet_site/urls.py
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("wallet.urls")),
]

# Serve uploaded files while DEBUG = True (development only)
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
