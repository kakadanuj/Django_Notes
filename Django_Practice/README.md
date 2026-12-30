# Django Practice

Mini projects from the Django phase of my Python Full Stack Development internship at Streamline Tech, Pune.

One Django project with five small apps. Each app covers one group of topics, from the first view to a REST API with full CRUD. All data is made up, and this is personal learning code, not company code.

## What is inside

| Days | Topic | App | Open (after `runserver`) |
|---|---|---|---|
| 2 | Views, URL routing, `include()` | `task_app` | `/task_app/display_message/`, `/task_app/about/` |
| 3-4 | Templates, `render()`, GET query parameters | `task_app` | `/task_app/home/`, `/task_app/date/`, `/task_app/calculator/?a=10&b=5&message=Add` |
| 5 | Template tags: `if`, `for` | `task_app` | `/task_app/ifdemo/`, `/task_app/fordemo/` |
| 6 | Consuming a REST API with `requests` (needs internet) | `task_app` | `/task_app/userdata/`, `/task_app/userdata2/` |
| 7 | POST, CSRF token, next/previous user (needs internet) | `task_app` | `/task_app/load_users/` |
| 8 | Models, migrations, admin panel | `database_app` | `/admin/` |
| 9 | Static files | `task_app` | `/task_app/static_demo/` |
| 10 | CRUD (Create, Read) with `ModelForm` | `intern_app` | `/intern_app/` |
| 11 | Full CRUD, search with `Q`, Bootstrap modals, messages | `crud_app` | `/crud_app/` |
| 12, 14 | REST API with Django REST Framework (GET, POST, PUT, PATCH, DELETE) | `rest_app` | `/rest_app/display_student/` |
| 13 | Media files, `ImageField`, product cards | `task_app` | `/task_app/display_products/` |

The home page (`/`) lists all of these.

## Run it locally

```
python -m venv venv
venv\Scripts\activate            # Windows (macOS/Linux: source venv/bin/activate)
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser # for the admin panel
python manage.py seed_demo_data  # optional: sample records and product images
python manage.py runserver
```

Open http://127.0.0.1:8000/

Run the tests (no internet needed, the external API is mocked):

```
python manage.py test
```

## REST API (rest_app)

| Method | URL | Does | Success |
|---|---|---|---|
| GET | `/rest_app/display_student/` | List students | 200 |
| POST | `/rest_app/add_student/` | Create a student | 201 |
| PUT | `/rest_app/update_student/<id>/` | Replace a student (all fields) | 200 |
| PATCH | `/rest_app/partial_update_student/<id>/` | Change some fields | 200 |
| DELETE | `/rest_app/delete_student/<id>/` | Delete a student | 204 |

Wrong data returns 400, a missing id returns 404, and a wrong method returns 405.

Example (POST body, raw JSON, in Postman):

```json
{ "name": "Rahul", "age": 21, "city": "Pune" }
```

## Things I learned while building this

- Redirect after saving a form, or a page refresh adds the same record twice.
- Every POST form needs `{% csrf_token %}`, or Django answers with 403.
- A missing record should return 404, not crash with a 500: handle `DoesNotExist`.
- Store phone numbers in a `CharField`, not an `IntegerField`.
- Run `makemigrations` and then `migrate` after every model change.

## Settings

`SECRET_KEY`, `DEBUG` and `ALLOWED_HOSTS` can be set with the environment variables `DJANGO_SECRET_KEY`, `DJANGO_DEBUG` and `DJANGO_ALLOWED_HOSTS`. The defaults are for local development only. Do not deploy with them.

## Next

Authentication, deployment and React.
