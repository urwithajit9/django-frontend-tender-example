from django.urls import path
from . import views

urlpatterns = [
    path("", views.tender_list, name="tender_list"),
    path("tenders/create/", views.create_tender, name="create_tender"),
    path(
        "create-api/", views.create_tender_api, name="create_tender_api"
    ),  # intermediate view
    path("company/new/", views.create_company, name="create_company"),
    path("megaproject/new/", views.create_megaproject, name="create_megaproject"),
    path(
        "create-megaproject/",
        views.create_megaproject_proxy,
        name="create_megaproject_api",
    ),
    path("tender/form/", views.create_tender_blank, name="create_blank_form"),
    path(
        "tender/form/<slug:slug>/",
        views.tender_prefill_form,
        name="tender_prefill_form",
    ),
    path("tender/select/", views.tender_list_partial, name="tender_list_partial"),
    path("setup/", views.setup_dashboard, name="setup_dashboard"),
    path("setup/megaprojects/", views.megaproject_setup_page, name="megaproject_setup"),
    path(
        "setup/megaprojects/upload/",
        views.megaproject_upload_csv,
        name="megaproject_upload_csv",
    ),
    path(
        "setup/megaprojects/import/",
        views.megaproject_import_csv,
        name="megaproject_import_csv",
    ),
    path("setup/company/", views.setup_company, name="setup_company"),
    path("company/bulkupload/", views.company_bulk_upload, name="company_bulk_upload"),
    path("product/bulkupload/", views.product_bulk_upload, name="product_bulk_upload"),
]
