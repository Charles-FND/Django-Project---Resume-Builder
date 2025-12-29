# Resume Builder (Django)

Minimal Resume Builder Django app scaffold.

Quick start:

1. Create and activate a Python virtualenv.
2. Install requirements:

```bash
pip install -r requirements.txt
```

3. Create MySQL database `shop_db` and ensure credentials in `resume_builder/settings.py` match.
4. Run migrations:

```bash
python manage.py migrate
```

5. Create superuser (optional):

```bash
python manage.py createsuperuser
```

6. Run server:

```bash
python manage.py runserver
```

Notes:
- PDF generation uses `xhtml2pdf`.
- Update `SECRET_KEY` and `DEBUG` in `resume_builder/settings.py` for production.
