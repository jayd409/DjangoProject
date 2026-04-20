# Django Login System

A Django web application built as part of the Consultadd Training Assignment. This project implements a complete user login system with signup, login, profile management, and full CRUD operations.

---

## Project Overview

This project demonstrates the use of Django's built-in features including model creation, views, URL routing, template rendering, and admin interface. All CRUD operations are tested using Postman.

---

## Tech Stack

- Python 3.14
- Django 6.0.4
- SQLite (default Django database)
- Postman (for API testing)

---

## Project Structure

```
LoginSystem/
├── manage.py
├── LoginSystem/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── Loginify/
    ├── models.py
    ├── views.py
    ├── urls.py
    ├── admin.py
    ├── migrations/
    │   └── 0001_initial.py
    └── templates/
        ├── signup.html
        └── login.html
```

---

## Setup Instructions

### 1. Clone the repository
```
git clone https://github.com/jayd409/DjangoProject.git
cd DjangoProject/LoginSystem
```

### 2. Create and activate virtual environment
```
python3 -m venv DjangoAssignment
source DjangoAssignment/bin/activate
```

### 3. Install Django
```
pip install django
```

### 4. Run migrations
```
python3 manage.py makemigrations
python3 manage.py migrate
```

### 5. Create superuser
```
python3 manage.py createsuperuser
```

### 6. Start the server
```
python3 manage.py runserver
```

---

## Features

### Task 1 — Project Setup
- Virtual environment named DjangoAssignment
- Django project named LoginSystem
- Django app named Loginify

### Task 2 — Views and URLs
- Hello World test view at /
- URL patterns defined for all endpoints

### Task 3 — Models, Signup and Login
- UserDetails model with username (primary key), email (unique), and password fields
- Signup view — registers a new user and redirects to login
- Login view — validates credentials and displays success message
- HTML templates for signup and login forms

### Task 4 — Admin Panel
- Superuser account created
- UserDetails model registered in Django admin
- Admin interface accessible at /admin/

### Task 5 — CRUD Operations
- Get all users — GET /users/
- Get single user by email — GET /users/email/
- Update user — POST /users/username/update/
- Delete user — DELETE /users/username/delete/

---

## API Endpoints

| Method | URL | Description |
|--------|-----|-------------|
| GET | / | Hello World test |
| GET/POST | /signup/ | User registration |
| GET/POST | /login/ | User login |
| GET | /users/ | Get all users |
| GET | /users/email/ | Get single user |
| POST | /users/username/update/ | Update user |
| DELETE | /users/username/delete/ | Delete user |
| GET | /admin/ | Django admin panel |

---

## Screenshots

All screenshots are located in the Django_SS/ folder.

### Browser
| Screenshot | Description |
|------------|-------------|
| task2_hello_world.png | Hello World page at / |
| task2_signup_form.png | Signup form |
| task2_login_form.png | Login form |
| task3_signup_redirect_to_login.png | Redirect to login after signup |
| task3_login_success.png | Login success message |
| task4_admin_login_page.png | Django admin login page |
| task4_admin_dashboard_userdetails.png | Admin dashboard with UserDetails |
| task5_browser_get_all_users.png | All users in browser |

### Postman
| Screenshot | Description |
|------------|-------------|
| task5_postman_get_all_users.png | GET all users |
| task5_postman_get_single_user.png | GET single user |
| task5_postman_update_user.png | POST update user |
| task5_postman_delete_user.png | DELETE user |

---

## Prepared By

Jay Desai
