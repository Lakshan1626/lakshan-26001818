# EX03 — CRUD Web Application Development Using Django

## Aim

Develop a Django and HTML web application that performs Create, Read, Update, and Delete operations on student records.

## Reference repository

This experiment follows the model, routing, views, and HTML workflow outlined in [ShabhanaaElango/FWAD-EX-03](https://github.com/ShabhanaaElango/FWAD-EX-03). The reference specifies student name and email fields and separate home, add, update, and delete operations. This project provides an original implementation and illustrative UI mockups for the CRUD states.

## Model

`Student` stores a primary key, name, unique email, and creation timestamp in the `students_student` SQLite table.

## Design steps

1. Create the Django project `crudsite` and app `students`.
2. Define the `Student` model and register it with Django admin.
3. Generate and apply database migrations.
4. Add URL routes for listing, adding, editing, and deleting students.
5. Implement ORM-backed views and a `ModelForm` for validation.
6. Create HTML templates for the directory, add/edit form, and delete confirmation.
7. Load ten illustrative records and run the development server.
8. Prepare illustrative views of the create, read, update, and delete states.

## Run locally

Python 3.10 or newer is recommended. From this directory:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py makemigrations students
python manage.py migrate
python manage.py seed_students
python manage.py runserver
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) for the CRUD interface or [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/) for the admin view.

## Illustrative UI mockups

- `screenshots/01-read-list-mockup.svg` — student directory
- `screenshots/02-create-mockup.svg` — create form
- `screenshots/03-update-mockup.svg` — edited record form
- `screenshots/04-delete-mockup.svg` — delete state

These are illustrative mockups, not screenshots captured from a running application. They are provided as visual examples and should not be presented as live execution evidence.

The sample names and `example.edu` addresses are illustrative. No real student data is included.

## Result

The application creates, lists, updates, and deletes student records through Django ORM using SQLite.

## GitHub repository

Repository URL: https://github.com/Lakshan1626/lakshan-26001818
