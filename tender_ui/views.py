import requests
import csv
import io
import json
from django.conf import settings
from django.shortcuts import get_object_or_404, render
from django.http import HttpResponseBadRequest, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

BASE_API = settings.BASE_API_URL


def get_auth_headers():
    return {"Authorization": f"Token {settings.API_AUTH_TOKEN}"}

def fetch_companies():
    companies = []
    url = f"{BASE_API}/crm/companies/"
    headers = {"Authorization": f"Token {settings.API_AUTH_TOKEN}"}

    while url:
        response = requests.get(url, headers=headers)
        if response.status_code != 200:
            break
        data = response.json()
        companies.extend(data["results"])
        url = data.get("next")  # follow pagination
    return companies


def fetch_megaprojects():
    response = requests.get(f"{BASE_API}/crm/megaprojects/", headers=get_auth_headers())
    if response.status_code == 200:
        return response.json()
    return []


def fetch_countries():
    response = requests.get(f"{BASE_API}/bigdata/country/countryinfo", headers=get_auth_headers())
    if response.status_code == 200:
        return response.json()
    return []

def fetch_tender(slug):
    response = requests.get(
        f"{BASE_API}/crm/user-megaprojects/{slug}/", headers=get_auth_headers()
    )
    return response.json() if response.status_code == 200 else None


def fetch_all_tenders():
    print("In fetch all tenders")
    response = requests.get(
        f"{BASE_API}/crm/user-megaprojects/", headers=get_auth_headers()
    )
    print(response.json())
    return response.json() if response.status_code == 200 else []


def fetch_status_choices():
    # You can hardcode or fetch from an endpoint if available
    return {
        "PLANNED": "Planned",
        "ONGOING": "Ongoing",
        "WON": "Won",
        "LOST": "Lost",
    }


@require_POST
def create_tender_api(request):
    # Collect form data
    data = request.POST.dict()

    # Add Authorization header with token from settings
    headers = {
        "Authorization": f"Token {settings.API_AUTH_TOKEN}",
        "Content-Type": "application/json",
    }

    # Call the API endpoint internally
    api_url = settings.BASE_API_URL + "/crm/megaprojects/"
    import json

    response = requests.post(api_url, headers=headers, json=data)

    if response.status_code == 201:
        # Success: fetch updated tender list
        # (or just return a success message or partial HTML)
        tenders = ...  # load tenders from DB or API for updated list

        return render(
            request, "tender_ui/partials/tender_list.html", {"tenders": tenders}
        )

    else:
        # Return error messages
        return HttpResponseBadRequest(
            json.dumps(response.json()), content_type="application/json"
        )


def tender_list_partial(request):
    api_url = settings.BASE_API_URL + "/crm/megaprojects/"
    response = requests.get(
        api_url,
        headers={"Authorization": f"Token {settings.API_AUTH_TOKEN}"},
    )
    tenders = response.json()
    return render(request, "tender_ui/_existing_tenders.html", {"tenders": tenders})


def create_tender_blank(request):
    companies = fetch_companies()
    return render(
        request,
        "tender_ui/partials/tender_form.html",
        {
            "companies": companies,
            "contract_status_choices": fetch_status_choices(),
            "readonly_megaproject": False,

        },
    )


def tender_prefill_form(request, slug):
    print(slug)
    slug = "ajit-test-project-goodfellow-bros"
    api_url = f"{settings.BASE_API_URL}/crm/user-megaprojects/{slug}/"
    print(f"The complete api endpoint path : {api_url}")
    response = requests.get(
        api_url, headers={"Authorization": f"Token {settings.API_AUTH_TOKEN}"}
    )
    data = response.json()
    companies = fetch_companies()
    # print(companies)
    print(data)
    contract_status_choices = fetch_status_choices()
    print(contract_status_choices)
    return render(
        request,
        "tender_ui/partials/tender_form.html",
        {
            "form_data": data,
            "readonly_megaproject": True,  # freeze field
            "companies": companies,
            "contract_status_choices": contract_status_choices,
        },
    )


def tender_list(request):
    tenders = fetch_all_tenders()

    return render(
        request,
        "tender_ui/tender_list.html",
        {
            "tenders": tenders,
            "api_token": settings.API_AUTH_TOKEN,
        },
    )


def create_tender(request):
    companies = fetch_companies()
    megapros = fetch_megaprojects()
    countries = fetch_countries()
    tenders = fetch_all_tenders()
    return render(
        request,
        "tender_ui/create_tender.html",
        {
            "tenders":tenders,
            "companies": companies,
            "megaprojects": megapros,
            "countries": countries,
            "api_token": settings.API_AUTH_TOKEN,
        },
    )


def create_company(request):
    return render(
        request,
        "tender_ui/_company_form.html",
        {
            "api_token": settings.API_AUTH_TOKEN,
        },
    )


def create_megaproject(request):
    # Define the 12 sector choices here or import from your model/constants
    sectors = [
        ("POWERPLANT", "Powerplant"),
        ("AIRPORT", "Airport"),
        ("RAILWAY", "Railway"),
        ("HIGHWAY", "Highway"),
        ("PORT", "Port"),
        ("BRIDGE", "Bridge"),
        ("HOSPITAL", "Hospital"),
        ("SCHOOL", "School"),
        ("RESIDENTIAL", "Residential"),
        ("COMMERCIAL", "Commercial"),
        ("INDUSTRIAL", "Industrial"),
        ("OTHER", "Other"),
    ]
    return render(
        request,
        "tender_ui/_megaproject_form.html",
        {
            "api_token": settings.API_AUTH_TOKEN,
            "sectors": sectors,
        },
    )


@csrf_exempt
def create_megaproject_proxy(request):
    if request.method == "POST":
        # forward POST data to remote API
        api_url = settings.BASE_API_URL + "/crm/megaprojects/"
        token = settings.API_AUTH_TOKEN
        headers = {
            "Authorization": f"Token {token}",
            "Content-Type": "application/json",
        }
        response = requests.post(api_url, data=request.body, headers=headers)
        return JsonResponse(response.json(), status=response.status_code)
    else:
        return JsonResponse({"error": "Method not allowed"}, status=405)


def setup_dashboard(request):
    # For now, just render the template
    return render(request, "tender_ui/setup_dashboard.html")


def megaproject_setup_page(request):
    return render(request, "tender_ui/setup_megaproject.html")


@csrf_exempt
def megaproject_upload_csv(request):
    if request.method == "POST" and request.FILES.get("csv_file"):
        file = request.FILES["csv_file"]
        decoded_file = file.read().decode("utf-8")
        io_string = io.StringIO(decoded_file)
        reader = csv.DictReader(io_string)

        rows = list(reader)

        return render(
            request, "tender_ui/partials/megaproject_csv_preview.html", {"rows": rows}
        )

    return JsonResponse({"error": "Invalid request"}, status=400)


@csrf_exempt
def megaproject_import_csv(request):
    if request.method == "POST":
        print("In bulk posting")
        raw_data = request.POST.get("data")
        print(f"Raw data from table: {raw_data}")
        parsed_data = json.loads(raw_data)

        # Post to external CRM endpoint
        api_url = f"{settings.BASE_API_URL}/crm/megaprojects/bulkupload/"
        headers = {
            "Authorization": f"Token {settings.API_AUTH_TOKEN}",
            "Content-Type": "application/json",
        }

        response = requests.post(api_url, json=parsed_data, headers=headers)

        if response.status_code in [200, 201]:
            return JsonResponse({"status": "success", "message": "Uploaded to CRM."})
        else:
            return JsonResponse(
                {"status": "error", "details": response.text}, status=500
            )

    return JsonResponse({"error": "Invalid request"}, status=400)


def parse_csv_file(file, expected_fields):
    decoded_file = io.TextIOWrapper(file, encoding="utf-8")
    reader = csv.DictReader(decoded_file)
    rows = []
    for row in reader:
        parsed_row = {key: row.get(key, "").strip() for key in expected_fields}
        rows.append(parsed_row)
    return rows


def setup_company(request):
    return render(request, "tender_ui/setup_company.html")


def company_bulk_upload(request):
    if request.method == "POST" and request.FILES.get("csv_file"):
        expected_fields = ["name", "country", "industry"]
        parsed_data = parse_csv_file(request.FILES["csv_file"], expected_fields)
        return render(
            request,
            "tender_ui/bulk_preview_modal.html",
            {
                "records": parsed_data,
                "submit_url": "/api/crm/companies/bulk_import/",
            },
        )
    return render(
        request,
        "tender_ui/bulk_upload.html",
        {
            "title": "Company Bulk Upload",
            "upload_url": request.path,
        },
    )


def product_bulk_upload(request):
    if request.method == "POST" and request.FILES.get("csv_file"):
        expected_fields = ["name", "category", "unit_price"]
        parsed_data = parse_csv_file(request.FILES["csv_file"], expected_fields)
        return render(
            request,
            "crm/bulk_preview_modal.html",
            {
                "records": parsed_data,
                "submit_url": "/api/crm/products/bulk_import/",
            },
        )
    return render(
        request,
        "crm/bulk_upload.html",
        {
            "title": "Product Bulk Upload",
            "upload_url": request.path,
        },
    )
