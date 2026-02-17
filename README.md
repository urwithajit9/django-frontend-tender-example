# Data Importer & Tender Management System

This Django application provides a robust interface for managing **Products**, **Tenders**, and **Megaprojects**. It features a dual-layer architecture: a local database for product management and a proxy-layer that integrates with an external CRM API for tender and megaproject workflows.

---

## 🚀 Key Features

* **File Import Engine:** Support for CSV, XLSX, XLS, and TSV files using `pandas`.
* **Data Preview & Selection:** Users can upload files, preview data in a table, and select specific rows to import via AJAX/HTMX.
* **CRM Integration:** Seamless interaction with an external CRM API for fetching companies, countries, and megaprojects.
* **Tender Workflow:** Prefilled forms, tender listing, and manual/bulk creation of megaprojects.
* **Modern UI:** Built with **Tailwind CSS**, **DaisyUI**, and **HTMX** for a reactive, single-page-app feel.

---

## 🛠️ Tech Stack

* **Backend:** Django, Pandas (Data processing), Requests (API Proxy)
* **Frontend:** Tailwind CSS, HTMX (Dynamic loading), Alpine.js/JavaScript
* **Database:** Local (SQLite/PostgreSQL) for Products; External API for CRM data.

---

## 📂 Project Structure & Modules

### 1. Product Management (`products/`)

Handles the local lifecycle of product data.

* **Models:** `Product` (Name, Category, Price, Unit).
* **Views:** * `upload_product_file`: Parses uploaded files into a preview state.
* `load_products`: An API-style endpoint that saves selected preview data to the database.



### 2. Tender & CRM UI (`tender_ui/`)

A sophisticated interface for managing external CRM entities.

* **API Proxying:** Functions like `fetch_companies` and `fetch_megaprojects` consume an external `BASE_API_URL` using a `Token`.
* **Bulk Uploads:** Dedicated views for bulk uploading Megaprojects and Companies via CSV.
* **Partial Rendering:** Uses HTMX to inject forms and lists (e.g., `_existing_tenders.html`) without reloading the page.

---

## 🔧 Installation & Setup

1. **Environment Variables:**
Ensure your `settings.py` includes the following for the CRM integration:
```python
BASE_API_URL = "https://api.yourcrm.com"
API_AUTH_TOKEN = "your_secret_token_here"

```


2. **Dependencies:**
```bash
pip install django pandas openpyxl requests django-tailwind

```


3. **Database Migrations:**
```bash
python manage.py makemigrations
python manage.py migrate

```



---

## 📖 Usage Guide

### Importing Products

1. Navigate to `/upload-file/`.
2. Upload a `.csv` or `.xlsx` file.
3. On the **Preview** page, check the boxes for the rows you want to keep.
4. Click **Import Selected**.

### Managing Tenders

1. Navigate to the **Tenders** dashboard (`/`).
2. Use **Setup System** to bulk-import Megaprojects via CSV.
3. Click **Create Tender** to fill out the pre-populated form linked to your CRM companies and projects.

---

## 🔗 URL Map

| Path | Purpose |
| --- | --- |
| `/upload-file/` | Product file upload portal |
| `/tenders/` | Main Tender listing dashboard |
| `/setup/` | System configuration (Companies/Projects) |
| `/setup/megaprojects/upload/` | CSV processing for projects |

