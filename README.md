# Django Project - Quick Start Guide

## Fastest Way to Start (No Typing!)

### Option 1: Double-click to Start Server
- **File:** `run_server.bat`
- **What it does:** Activates venv + starts Django server automatically
- **Just double-click and go!**

### Option 2: Double-click to Activate Only
- **File:** `activate_vnev.bat`
- **What it does:** Opens Command Prompt with venv activated
- **Then you can run commands manually**

---

## Manual Commands (if you prefer typing)

### 1. Activate Virtual Environment (PowerShell)
```powershell
cd "D:\django proj\motivehub"
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass -Force
. .\vnev\Scripts\Activate.ps1
```

### 2. Start Django Server
```powershell
python manage.py runserver
```
- Server will start at: **http://127.0.0.1:8000/**

### 3. Create Migrations (after model changes)
```powershell
python manage.py makemigrations
```

### 4. Apply Migrations to Database
```powershell
python manage.py migrate
```

### 5. Create Admin User (for Django admin panel)
```powershell
python manage.py createsuperuser
```

### 6. Access Django Admin Panel
- After creating superuser, visit: **http://127.0.0.1:8000/admin/**

### 7. Deactivate Virtual Environment
```powershell
deactivate
```

---

## Project Structure

- **`manage.py`** — Main Django management file
- **`motivehub/`** — Main project settings
  - `settings.py` — Project configuration
  - `urls.py` — Main URL routing
- **`store/`** — Main app for products, categories, subcategories
  - `models.py` — Database models
  - `views.py` — View logic
  - `urls.py` — App URL routing
  - `forms.py` — Django forms
  - `templates/` — HTML templates
- **`vnev/`** — Virtual environment (do NOT edit)
- **`db.sqlite3`** — SQLite database

---

## Key URLs

| URL | Purpose |
|-----|---------|
| http://127.0.0.1:8000/ | Home page |
| http://127.0.0.1:8000/product/add/ | Add new product |
| http://127.0.0.1:8000/products/ | View all products |
| http://127.0.0.1:8000/admin/ | Django admin panel |

---

## Database Models

### Category
- Main item type (Car, Bike, etc.)

### SubCategory
- Brand/Company/Model under a Category
- Fields: name, company

### Product
- Individual product listing
- Fields: name, category, subcategory, price, image, description, stock, size

---

## Add Product Form Flow

1. **Product Name** → Enter product name
2. **Product Type** → Select Category (Car, Bike, etc.)
3. **Brand/Company** → Select SubCategory (brand/model) → Company auto-displays
4. **Price** → Enter price
5. **Image** → Upload product image
6. **Description** → Add product description
7. **Stock** → Enter stock quantity
8. **Save** → Click Save Product

---

## Quick Troubleshooting

| Problem | Solution |
|---------|----------|
| "ModuleNotFoundError: No module named 'django'" | Activate venv first |
| "TemplateDoesNotExist" | Check template file path in templates folder |
| "Cannot use ImageField because Pillow is not installed" | Already installed; restart server |
| Server won't start | Check port 8000 is free; restart with different port: `python manage.py runserver 8001` |

---

## Need More Help?

Just ask! I can help with:
- Adding more features
- Fixing errors
- Database changes
- Template/UI improvements
- API endpoints
