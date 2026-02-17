from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("tender_ui.urls")),
    path("data-importer/", include("data_importer.urls")),
]
