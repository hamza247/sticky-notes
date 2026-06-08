# Sticky Notes Application

This is a simple Django sticky notes application.

## Features

- Create a note
- View all notes
- View note details
- Update a note
- Delete a note
- Unit tests for models, forms, and views

## How to Run

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

On Windows:

```bash
venv\Scripts\activate
```

## Run Tests

```bash
python manage.py test
```
