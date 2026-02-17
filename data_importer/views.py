# products/views.py
import pandas as pd
from django.shortcuts import render, redirect
from .forms import ProductUploadForm
from .models import Product
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse


def upload_product_file(request):
    if request.method == "POST":
        form = ProductUploadForm(request.POST, request.FILES)
        if form.is_valid():
            file = request.FILES["file"]
            try:
                df = parse_file(file)
                request.session["parsed_data"] = df.to_dict(orient="records")
                return render(
                    request,
                    "data_importer/products/preview.html",
                    {"data": df.to_dict(orient="records")},
                )
            except Exception as e:
                return render(
                    request,
                    "data_importer/products/upload.html",
                    {"form": form, "error": str(e)},
                )
    else:
        form = ProductUploadForm()
    return render(request, "data_importer/products/upload.html", {"form": form})


@csrf_exempt
def load_products(request):
    if request.method == "POST":
        import json

        data = json.loads(request.body)
        for row in data.get("rows", []):
            Product.objects.create(
                name=row.get("name"),
                category=row.get("category"),
                description=row.get("description"),
                unit=row.get("unit"),
                price=row.get("price", 0),
            )
        return JsonResponse({"status": "success", "message": "Products imported."})
    return JsonResponse({"status": "error"}, status=400)


def parse_file(file):
    ext = file.name.split(".")[-1]
    if ext in ["csv"]:
        df = pd.read_csv(file)
    elif ext in ["xlsx", "xls"]:
        df = pd.read_excel(file)
    elif ext in ["tsv"]:
        df = pd.read_csv(file, sep="\t")
    else:
        raise ValueError("Unsupported file format.")
    return df
