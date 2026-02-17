# products/urls.py
from django.urls import path
from .views import upload_product_file, load_products

urlpatterns = [
    path("upload-file/", upload_product_file, name="upload_products"),
    path("load-products/", load_products, name="load_products"),
]
