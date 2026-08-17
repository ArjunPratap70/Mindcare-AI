# MindCare AI — Complete Django + Flask Project

## What is included

This project is a complete Python conversion with:

- Django web application
- SQLite database
- Django models for mood and journal entries
- 10-question wellness assessment
- Result scoring and recommendations
- Dashboard
- Persistent mood tracker
- Persistent journal
- Resources page
- Profile stored locally in browser
- Flask API
- Mood-trend prediction using NumPy + scikit-learn
- Supportive chat endpoint
- Professional responsive HTML/CSS/JavaScript UI

## Project structure

```text
MindCare_AI_Complete/
├── manage.py
├── flask_api.py
├── requirements.txt
├── run_django.bat
├── run_flask.bat
├── README.md
├── mindcare/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── core/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── views.py
│   └── migrations/
│       ├── __init__.py
│       └── 0001_initial.py
├── templates/
│   ├── base.html
│   ├── home.html
│   ├── assessment.html
│   ├── results.html
│   ├── dashboard.html
│   ├── mood.html
│   ├── journal.html
│   ├── resources.html
│   └── profile.html
└── static/
    ├── css/style.css
    └── js/app.js
```

## Windows setup

Open Command Prompt inside this project folder:

```bash
python -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open:

http://127.0.0.1:8000/

## Start Flask API

Open a second terminal in the same folder:

```bash
venv\Scripts\activate
python flask_api.py
```

Flask runs at:

http://127.0.0.1:5000/

Test:

http://127.0.0.1:5000/health

## Optional Django admin

```bash
python manage.py createsuperuser
python manage.py runserver
```

Then visit:

http://127.0.0.1:8000/admin/

## Notes

The Django site and Flask API are intentionally separate services. The Django application handles the main website and database; Flask exposes AI/data endpoints that can later be connected to a real ML model or LLM provider.

This is an educational wellness application, not a medical diagnostic system.
