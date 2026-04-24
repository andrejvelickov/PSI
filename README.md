# Restaurant Management System — Django Web Application

A full-stack web application for restaurant management developed as a university project for the **Software Engineering Principles (PSI)** course at ETF Belgrade. The system supports three distinct user roles — Admin, Waiter (*Konobar*), and Manager (*Menadžer*) — and is built with **Django** (Python), HTML/CSS/JavaScript frontend, and a relational SQL database.

---

## Overview

The project follows a complete software engineering lifecycle:
- Requirements specification (project documents `PZ_1.0.pdf` → `PZ_2.0.pdf`)
- Database design with a dedicated specification document
- UML modeling (class diagram, sequence diagrams, use case diagrams)
- UI prototyping
- Full Django implementation with role-based access
- Automated testing — Selenium IDE, WebDriver, and Django unit tests

---

## Repository Structure

```
PSI/
├── DjangoProject/
│   ├── DjangoProject/       # Django project settings, URLs, WSGI
│   ├── projekat/            # Main Django app — models, views, URLs
│   ├── static/              # CSS, JavaScript, images
│   ├── templates/           # HTML templates
│   ├── venv/                # Python virtual environment
│   ├── manage.py            # Django CLI entry point
│   └── class_diagram.png    # Class diagram
├── SSU/                     # System-level use case specs per role
│   ├── Admin/               # Admin role SSU diagrams
│   ├── Konobar/             # Waiter role SSU diagrams
│   └── Menadzer/            # Manager role SSU diagrams
├── Selenium IDE testovi/    # Selenium IDE test suites (.side files)
├── UML/                     # UML diagrams (sequence, use case)
├── baza/
│   ├── skripta_za_bazu.sql              # Database schema script
│   └── Specifikacije baze podataka.pdf  # Database specification document
├── prototipovi/             # UI/UX wireframes and prototypes
├── PZ_1.0.pdf               # Project specification v1.0
├── PZ_1.1.pdf               # Project specification v1.1
└── PZ_2.0.pdf               # Project specification v2.0
```

---

## User Roles

The application implements three role-based access levels:

| Role | Serbian | Responsibilities |
|------|---------|-----------------|
| **Admin** | Admin | User management, system configuration, full access |
| **Manager** | Menadžer | Menu management, inventory tracking, reports, staff oversight |
| **Waiter** | Konobar | Order taking, table management, item availability updates |

Each role has its own set of views, templates, and permissions enforced at the Django view level.

---

## Technology Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python 3, Django |
| Frontend | HTML5, CSS3, JavaScript |
| Database | SQLite (Django default) / relational SQL |
| Testing | Selenium IDE, Django WebDriver, Django unit tests |
| Diagrams | UML (class, sequence, use case) |
| Prototyping | UI wireframes (`prototipovi/`) |

---

## Setup & Running

### 1. Create and activate virtual environment

```bash
cd DjangoProject
python -m venv venv
source venv/bin/activate        # Linux/macOS
venv\Scripts\activate           # Windows
```

### 2. Install dependencies

```bash
pip install django
```

### 3. Apply migrations and run

```bash
python manage.py migrate
python manage.py createsuperuser   # Create admin account
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000`.

### 4. Initialize the database (optional)

To populate the database from the SQL script:

```bash
# Run baza/skripta_za_bazu.sql against your database
```

---

## Testing

### Django Unit Tests
```bash
python manage.py test
```

### Selenium WebDriver Tests
Selenium WebDriver test scripts are located under `SSU/Konobar/`, `SSU/Admin/`, and `SSU/Menadzer/`. Make sure `geckodriver` (Firefox) or `chromedriver` is installed and the Django dev server is running before executing them.

### Selenium IDE
Test suites recorded with Selenium IDE are located in `Selenium IDE testovi/` as `.side` files. Open them with the [Selenium IDE browser extension](https://www.selenium.dev/selenium-ide/).

---

## Documentation

| Document | Description |
|----------|-------------|
| `PZ_1.0.pdf` | Initial project specification |
| `PZ_1.1.pdf` | Updated requirements |
| `PZ_2.0.pdf` | Final project specification |
| `baza/Specifikacije baze podataka.pdf` | Database design specification |
| `DjangoProject/class_diagram.png` | Class diagram |
| `UML/` | Sequence diagrams and use case diagrams |
| `prototipovi/` | UI wireframes and prototypes |

---

## Authors

**Andrej Veličkov**, **Aleksa Sekulić**, **Lazar Stanivuković** & **sojky**  
ETF Belgrade — Software Engineering Principles (PSI) course project
