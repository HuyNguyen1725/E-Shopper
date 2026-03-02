# E-Shopper

Database-driven e-commerce web application built with Django and MySQL.

## Features
- User authentication
- Shopping cart management
- Order processing
- Blog and commenting system

## Tech Stack
- Django
- MySQL
- Bootstrap
- jQuery (AJAX)
- HTML / CSS

## Installation & Setup

### 1. Clone repository

```bash
git clone https://github.com/your-username/E-Shopper.git
cd E-Shopper
```

---

### 2. Create virtual environment

#### macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

If `requirements.txt` does not exist, generate it:

```bash
pip freeze > requirements.txt
pip install -r requirements.txt
```

---

### 4. Configure MySQL database

Make sure MySQL is installed and running.

Update database settings in `settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'your_db_name',
        'USER': 'your_db_user',
        'PASSWORD': 'your_password',
        'HOST': '127.0.0.1',
        'PORT': '3306',
    }
}
```

---

### 5. Apply migrations

```bash
python manage.py migrate
```

---

### 6. Create superuser (Admin account)

```bash
python manage.py createsuperuser
```

---

### 7. Run development server

```bash
python manage.py runserver
```

Open in browser:

```
http://127.0.0.1:8000/
```

Admin panel:

```
http://127.0.0.1:8000/admin/
```
