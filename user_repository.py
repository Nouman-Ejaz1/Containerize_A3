import os

import psycopg
from dotenv import load_dotenv


load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL is not set")


conn = psycopg.connect(DATABASE_URL)


conn.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    id SERIAL PRIMARY KEY,
    title TEXT NOT NULL,
    done BOOLEAN NOT NULL
)
""")


count = conn.execute("SELECT COUNT(*) FROM tasks").fetchone()[0]

if count == 0:
    with conn.cursor() as cursor:
        cursor.executemany(
            """
            INSERT INTO tasks (title, done)
            VALUES (%s, %s)
            """,
            [
                ("Learn FastAPI", False),
                ("Build CRUD API", False),
                ("Test the API", True)
            ]
        )

conn.commit()


def get_tasks():
    with conn.cursor() as cursor:
        cursor.execute("SELECT * FROM tasks")
        rows = cursor.fetchall()

    return rows


def get_task(task_id):
    with conn.cursor() as cursor:
        cursor.execute(
            "SELECT * FROM tasks WHERE id = %s",
            (task_id,)
        )
        row = cursor.fetchone()

    return row