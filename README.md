# CampusFix — University IT Complaint Management

Django project folder: `health-dashboard`  
Django project package: `health_dashboard`  
Django app: `tickets`

## Requirements
- Python 3.10+
- Django 5.2 or a compatible later release below 6.1
- Bootstrap 5 is linked through the official CDN in the templates. Internet access is required for the CDN; you may replace it with local Bootstrap 5 files.

## Setup (Windows PowerShell)
```powershell
cd health-dashboard
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py seed_demo
python manage.py runserver
```
Open http://127.0.0.1:8000/.

## Demo accounts
- Staff: `staff1` / `Staff12345`
- Student: `student1` / `Student12345`

Change demo passwords before using the project beyond a local assessment.

## Regenerate requirements from the active virtual environment
After installing the required packages, run:
```powershell
pip freeze > requirements.txt
```
The committed requirements file lists the direct Django dependency; regenerate it with `pip freeze` if your installed environment includes additional packages.

## Git
The repository is initialized inside this folder. Inspect the task-by-task history with:
```powershell
git log --oneline
```

## Included functionality
- Authenticated users can view all tickets and report a new ticket.
- A ticket automatically records its reporter.
- Users can edit only tickets they reported; other logged-in users receive HTTP 403.
- Ticket categories and Low / Medium / High priority levels.
- Admin management for categories and tickets.
- `queries.txt` contains the two requested ORM queries.

## Submission
The `.venv` directory and `db.sqlite3` are not included. Create the environment and database locally using the setup commands above.
