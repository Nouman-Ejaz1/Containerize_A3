from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

import user_repository

app = FastAPI()


@app.get("/")
def root():
    return {
        "name": "Task API",
        "version": "1.0",
        "endpoints": ["/tasks"]
    }


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/tasks")
def get_tasks():
    rows = user_repository.get_tasks()

    return [
        {
            "id": row[0],
            "title": row[1],
            "done": bool(row[2])
        }
        for row in rows
    ]


@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    row = user_repository.get_task(task_id)

    if not row:
        return JSONResponse(
            status_code=404,
            content={"error": "Task not found"}
        )

    return {
        "id": row[0],
        "title": row[1],
        "done": bool(row[2])
    }


@app.post("/tasks", status_code=201)
async def create_task(request: Request):
    data = await request.json()

    title = data.get("title")

    if not title or not isinstance(title, str) or not title.strip():
        return JSONResponse(
            status_code=400,
            content={"error": "Title is required"}
        )

    row = user_repository.create_task(title.strip())

    return {
        "id": row[0],
        "title": row[1],
        "done": bool(row[2])
    }


@app.put("/tasks/{task_id}")
async def update_task(task_id: int, request: Request):
    data = await request.json()

    title = data.get("title")
    done = data.get("done")

    if title is not None:
        if not isinstance(title, str) or not title.strip():
            return JSONResponse(
                status_code=400,
                content={"error": "Title cannot be empty"}
            )

        title = title.strip()

    row = user_repository.update_task(
        task_id,
        title,
        done
    )

    if not row:
        return JSONResponse(
            status_code=404,
            content={"error": f"Task {task_id} not found"}
        )

    return {
        "id": row[0],
        "title": row[1],
        "done": bool(row[2])
    }


@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int):
    deleted = user_repository.delete_task(task_id)

    if not deleted:
        return JSONResponse(
            status_code=404,
            content={"error": f"Task {task_id} not found"}
        )

    return
    