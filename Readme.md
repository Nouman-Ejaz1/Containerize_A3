# Containerized Task API (FastAPI + PostgreSQL)

A simple Task CRUD API made with Python, FastAPI, and PostgreSQL, containerized with Docker and Docker Compose so the whole stack starts with a single command.

![Swagger UI](images/swagger_ui.png)

## What I used

* Python 3.11
* FastAPI & Uvicorn
* PostgreSQL 16
* psycopg (PostgreSQL driver)
* python-dotenv
* Docker & Docker Compose

## How to run

1. Copy the example environment file:

```bash
cp .env.example .env
```

2. Start the app and the database together:

```bash
docker compose up --build
```

The API will start on:

```text
http://localhost:8000
```

Interactive Swagger docs are available at:

```text
http://localhost:8000/docs
```

## Environment Variables

Database settings are kept in `.env` (which is ignored by Git).

* **Local connection:** `DATABASE_URL=postgres://postgres:dev@localhost:5432/tasks`
* **Inside Docker Compose:** The API automatically connects to the database container using `postgres://postgres:dev@db:5432/tasks`

## Endpoints

| Method | Endpoint | Description | Status Codes |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | API info | `200 OK` |
| `GET` | `/health` | Health check | `200 OK` |
| `GET` | `/tasks` | Get all tasks | `200 OK` |
| `GET` | `/tasks/{id}` | Get single task | `200 OK`, `404 Not Found` |
| `POST` | `/tasks` | Create a task | `201 Created`, `400 Bad Request` |
| `PUT` | `/tasks/{id}` | Update title or done state | `200 OK`, `400 Bad Request`, `404 Not Found` |
| `DELETE` | `/tasks/{id}` | Delete a task | `204 No Content`, `404 Not Found` |

## CRUD Operations

### 1. Create a task (`POST /tasks`)

Send:

```json
{
  "title": "Build Docker stack"
}
```

* **Validation:** Rejects empty or whitespace-only titles with `400 Bad Request`.
* **Response:** Returns `201 Created` with the new row and auto-generated ID.

### 2. Read tasks (`GET /tasks` or `GET /tasks/{id}`)

* Returns the full list of tasks or a single task by ID.
* Returns `404 Not Found` if the ID does not exist.

### 3. Update a task (`PUT /tasks/{id}`)

Send:

```json
{
  "title": "Build Docker stack",
  "done": true
}
```

* Updates either the title, the done state, or both using parameterized SQL queries.
* Returns `200 OK` on success, or `404 Not Found` if the task does not exist.

### 4. Delete a task (`DELETE /tasks/{id}`)

* Deletes the row matching the ID.
* Returns `204 No Content` on success, or `404 Not Found` if the task does not exist.

## Sample curl Output

Testing `GET /tasks` directly from the terminal:

```http
HTTP/1.1 200 OK
date: Tue, 18 Aug 2026 13:10:48 GMT
server: uvicorn
content-length: 192
content-type: application/json

[
  {"id": 1, "title": "Learn FastAPI", "done": false},
  {"id": 2, "title": "Build CRUD API", "done": false},
  {"id": 3, "title": "Test the API", "done": true},
  {"id": 4, "title": "Persistence test task", "done": false}
]
```

## Database & Persistence Proof

The database automatically initializes the `tasks` table and seeds 3 starter tasks on the first run only.

Data persists across container restarts because PostgreSQL data is saved to a named Docker volume (`taskdata`).

![Database Screenshot](images/db_screenshot.png.png)

## What I learned

* Moving storage from SQLite to PostgreSQL without changing how the API endpoints behave.
* Keeping database credentials safe in a `.env` file and reading them with `python-dotenv`.
* Writing safe SQL using parameterized queries (`%s` placeholders) instead of string formatting.
* Building a container image for FastAPI with a `Dockerfile`.
* Using `docker compose` to run the app and database together, with a database healthcheck so the API waits for PostgreSQL to finish starting before connecting.
* Using Docker named volumes so database rows are not lost when containers are stopped and removed.

## Project files

```text
.env.example
.gitignore
compose.yaml
Dockerfile
main.py
user_repository.py
requirements.txt
Readme.md
images/
    db_screenshot.png
    swagger_ui.png
```
