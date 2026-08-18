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


count = conn.execute(
    "SELECT COUNT(*) FROM tasks"
).fetchone()[0]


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
        cursor.execute(
            "SELECT id, title, done FROM tasks ORDER BY id"
        )
        return cursor.fetchall()


def get_task(task_id):
    with conn.cursor() as cursor:
        cursor.execute(
            """
            SELECT id, title, done
            FROM tasks
            WHERE id = %s
            """,
            (task_id,)
        )
        return cursor.fetchone()


def create_task(title):
    with conn.cursor() as cursor:
        cursor.execute(
            """
            INSERT INTO tasks (title, done)
            VALUES (%s, %s)
            RETURNING id, title, done
            """,
            (title, False)
        )

        row = cursor.fetchone()

    conn.commit()

    return row


def update_task(task_id, title=None, done=None):
    existing = get_task(task_id)

    if not existing:
        return None

    current_title = existing[1]
    current_done = existing[2]

    if title is None:
        title = current_title

    if done is None:
        done = current_done

    with conn.cursor() as cursor:
        cursor.execute(
            """
            UPDATE tasks
            SET title = %s, done = %s
            WHERE id = %s
            RETURNING id, title, done
            """,
            (title, done, task_id)
        )

        row = cursor.fetchone()

    conn.commit()

    return row


def delete_task(task_id):
    with conn.cursor() as cursor:
        cursor.execute(
            """
            DELETE FROM tasks
            WHERE id = %s
            RETURNING id
            """,
            (task_id,)
        )

        row = cursor.fetchone()

    conn.commit()

    return row is not None