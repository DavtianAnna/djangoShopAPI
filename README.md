# Django Shop API 🛒

A simple and scalable e-commerce backend built with Django and Django REST Framework.  
It provides a structured API for managing product categories, products, images, and technical parameters.

---

## 🚀 Features

- Base categories and sub categories (brand-based structure)
- Product management with:
  - Price & discount system
  - Final price calculation
  - Color variations
- Product images with ordering support
- Technical parameters (CPU, RAM, GPU, etc.)
- Fully RESTful API using Django REST Framework
- Django Admin customization with inline editing
- Optimized queries using `select_related` and `prefetch_related`

---

## 🧱 Tech Stack

- Python 3.x
- Django
- Django REST Framework
- SQLite 

---

## 📦 Project Structure

- **BaseCategory** → Main product categories  
- **CategoryType** → Brand or sub-category under base category  
- **Product** → Main product entity  
- **ProductImage** → Multiple images per product  
- **Parameter** → Technical specs for each product  

---

## 🔗 API Endpoints

| Endpoint | Description |
|----------|-------------|
| `/base-categories/` | List & manage base categories |
| `/category-types/` | Manage category types |
| `/products/` | CRUD products |
| `/parameters/` | Product technical parameters |

---

## ⚙️ Installation

```bash
git clone https://github.com/your-username/your-repo.git
cd your-repo

python -m venv venv
# Linux: source venv/bin/activate # Windows: venv\Scripts\activate

pip install -r requirements.txt

python manage.py migrate
python manage.py runserver
