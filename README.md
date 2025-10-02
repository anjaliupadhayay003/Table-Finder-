TableFinder — OpenTable-like Django clone (with Manager Dashboard)
=================================================================

This archive contains a Django project scaffold with a Restaurant Manager Dashboard.
It does NOT include a prebuilt SQLite database. Instead, run migrations and then run
the included seed scripts to populate the database and create a manager account.

Steps to run locally:
1. Install Python 3.10+ and create a virtualenv:
     python -m venv venv
     source venv/bin/activate    (or venv\Scripts\activate on Windows)
2. Install dependencies:
     pip install -r requirements.txt
3. Apply migrations:
     python manage.py migrate
4. Seed the database with restaurants, menus, and reviews:
     python seed_data.py
5. (Optional) Create a superuser for admin:
     python manage.py createsuperuser
6. Create a manager user and assign to a restaurant (default restaurant id 1):
     python create_manager.py --username manager --email manager@example.com --password manager123 --restaurant 1
7. Run the dev server:
     python manage.py runserver
8. Open http://127.0.0.1:8000/ to view the site. Manager dashboard at /dashboard/ (login required).
   Admin panel at /admin/.

Notes:
- The manager user must log in via /admin/ or you can create a frontend login if you prefer.
- If you want, I can add a simple login page for managers on the site and a "Logout" link.
- Next steps I can add: Docker + docker-compose, React frontend, maps/photos, email/SMS integration.


---
### Extra Info
- Superuser: `admin` / `admin123` (for /admin/)
- Manager: `manager` / `manager123`
- Run `python smoke_test.py` after starting server to auto-check basics.
- If migrations complain, run: `python manage.py migrate --fake`.
