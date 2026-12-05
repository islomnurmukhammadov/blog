# Islom's Blog API

A REST API for a personal blog and a collection of notes, built with Django and Django REST Framework. The backend uses PostgreSQL to store posts and provides public, read-only endpoints for a frontend or other API clients. Posts are managed through Django's built-in admin panel.

## Features

- Retrieve a list of post IDs and titles.
- Retrieve a complete post by its ID, including its content and creation timestamp.
- Create, edit, and delete posts through Django Admin.
- Explore the API using interactive ReDoc documentation.
- Run the backend and PostgreSQL together with Docker Compose.
- Test serializers and API views using Django's test framework.

## Tech Stack

| Technology | Purpose |
| --- | --- |
| Python 3.15 | Programming language |
| Django 6.1.4 | Backend framework |
| Django REST Framework 3.18.3 | REST API |
| PostgreSQL 18.7 | Relational database |
| drf-yasg | OpenAPI schema and ReDoc documentation |
| Psycopg2 | PostgreSQL database adapter |
| Pipenv | Dependency management |
| Docker & Docker Compose | Containerized development |

## Project Structure

```text
.
├── blog/
│   ├── migrations/
│   ├── admin.py
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── tests.py
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── .gitignore
├── docker-compose.yaml
├── Dockerfile
├── entrypoint.sh
├── manage.py
├── Pipfile
├── Pipfile.lock
└── README.md
```

## Getting Started

Run the following commands from the repository root, which contains `manage.py` and `docker-compose.yaml`.

### Option 1: Docker Compose

**Prerequisites:** Docker and Docker Compose.

```bash
chmod +x entrypoint.sh
docker compose up -d db
```

Check that PostgreSQL is ready before starting the application:

```bash
docker compose exec db pg_isready -h 127.0.0.1 -U postgres -d blogdb
```

Once PostgreSQL reports `accepting connections`, start the backend:

```bash
docker compose up --build
```

The entrypoint applies database migrations automatically and starts the Django development server at <http://localhost:8000>.

The PostgreSQL container uses port `5432` internally. Its published host port is `5433`, allowing a separate local PostgreSQL instance to use port `5432`.

To create an admin account, run the following command in a separate terminal from the same directory:

```bash
docker compose exec app python manage.py createsuperuser
```

To stop the containers:

```bash
docker compose down
```

### Option 2: Local Development

**Prerequisites:** Python 3.15, Pipenv, and a running PostgreSQL instance.

```bash
pipenv sync
```

Create a PostgreSQL database named `blogdb` and configure the environment variables for your local database account:

```bash
export POSTGRES_USER=postgres
export POSTGRES_PASSWORD='your-local-password'
export POSTGRES_HOST=127.0.0.1
```

Replace the example password with the password of your PostgreSQL account. Ensure that the account has access to `blogdb`.

```bash
pipenv run python manage.py migrate
pipenv run python manage.py createsuperuser
pipenv run python manage.py runserver
```

### Database Configuration

| Setting | Local development | Docker Compose |
| --- | --- | --- |
| Database name | `blogdb` | `blogdb` |
| `POSTGRES_HOST` | `127.0.0.1` | `db` |
| `POSTGRES_USER` | Your database user | Configured in Compose |
| `POSTGRES_PASSWORD` | Your database password | Configured in Compose |
| Database port | `5432` | `5432` (internal) |

The current Django settings read the host, username, and password from environment variables. The database name and port are fixed in `config/settings.py`. Docker Compose supplies the environment variables for containerized development.

## API Reference

Base URL: `http://localhost:8000/api/`

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/api/titles/` | Retrieve all post IDs and titles. |
| `GET` | `/api/post/{pk}/` | Retrieve a single post by its primary key. |

Both endpoints are publicly accessible without authentication. The API is read-only; post management is handled by authenticated staff users through Django Admin, subject to their permissions.

### List Post Titles

```bash
curl http://localhost:8000/api/titles/
```

Example response (`200 OK`):

```json
[
  {
    "id": 1,
    "title": "Getting Started with Django"
  }
]
```

### Retrieve a Post

```bash
curl http://localhost:8000/api/post/1/
```

Example response (`200 OK`):

```json
{
  "id": 1,
  "title": "Getting Started with Django",
  "body": "My notes on building REST APIs with Django.",
  "datetime": "2026-12-05T10:00:00Z"
}
```

A request for a post that does not exist returns `404 Not Found`.

### API Documentation and Admin

| Interface | URL |
| --- | --- |
| ReDoc API documentation | [localhost:8000/api/docs/](http://localhost:8000/api/docs/) |
| Django Admin | [localhost:8000/admin/](http://localhost:8000/admin/) |

## Data Model

The `Post` model represents an individual blog entry.

| Field | Type | Description |
| --- | --- | --- |
| `id` | BigAutoField | Automatically generated primary key |
| `title` | CharField | Required; up to 150 characters |
| `body` | TextField | Required; configured maximum length of 10,000 characters |
| `datetime` | DateTimeField | Automatically set on creation |

## Testing

Run the test suite locally:

```bash
pipenv run python manage.py test
```

Or, with the Docker application running:

```bash
docker compose exec app python manage.py test
```

The test suite contains four test methods covering post serialization, title list serialization, individual post retrieval, and title list retrieval. The configured PostgreSQL account must have permission to create the test database.

## Development Notes

The current configuration is intended for development, not production. Before deploying:

- Move the Django secret key and database credentials out of source code and Compose configuration into secure environment variables. Rotate any credentials that have already been published.
- Disable `DEBUG`, configure `ALLOWED_HOSTS`, and replace `runserver` with a production WSGI or ASGI server.
- Correct the PostgreSQL 18 volume mount target from `/var/lib/postgres` to `/var/lib/postgresql` for persistent database storage. Back up existing database data before changing the mount.
- Configure the application's `depends_on` to wait for `service_healthy` so migrations do not start before PostgreSQL is ready.
- Add a `.dockerignore` to keep local database files, virtual environments, and secrets out of Docker build contexts.

---

Built with Django and Django REST Framework.
