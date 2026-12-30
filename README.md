<div align="center">
  <h1>🍽️ Little Lemon Restaurant Web App</h1>
  <p>A Django web application for the Little Lemon Mediterranean restaurant featuring menu browsing, dish detail pages, and validated table reservations.</p>

  <p>
    <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
    <img src="https://img.shields.io/badge/Django-5.x-092E20?style=for-the-badge&logo=django&logoColor=white" alt="Django" />
    <img src="https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white" alt="HTML5" />
    <img src="https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white" alt="CSS3" />
  </p>
</div>

---

## ✨ Features

- **Pages:** Home showcase, About story, Menu catalog, individual Menu Item details (`404`-safe via `get_object_or_404`), and Table Booking
- **Validated Reservations:** Custom `BookingForm` validating guest counts (`1–20`), optional comments, and Post-Redirect-Get (PRG) confirmation banners
- **Django Admin:** Both `Menu` and `Booking` models registered with clean `__str__` representations
- **Accessible Responsive UI:** Semantic markup, `alt` attributes, labeled submit controls, map iframe title, and mobile-friendly CSS layout

---

## 🗂️ Project Structure

```text
Programming-in-Python-Meta/
├── littlelemon/              # Project settings, WSGI/ASGI & root URLs
├── restaurant/
│   ├── migrations/           # Database migrations
│   ├── static/               # CSS stylesheets & images
│   ├── templates/            # Base layout, partials & page templates
│   ├── admin.py              # Admin registrations (Menu, Booking)
│   ├── forms.py              # BookingForm with validation
│   ├── models.py             # Booking & Menu models
│   ├── views.py              # Page & reservation handlers
│   └── tests.py              # Automated view & booking tests
├── requirements.txt
└── manage.py
```

---

## 🚀 Quick Start

```bash
git clone https://github.com/MohannadBassem/Programming-in-Python-Meta.git
cd Programming-in-Python-Meta

python -m venv .venv
source .venv/bin/activate      # On Windows: .venv\Scripts\activate

pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Visit `http://127.0.0.1:8000/`.

---

## 🧪 Running Tests

```bash
python manage.py test
```
