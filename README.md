# Task API — FlyRank Internship, AI Backend Track 

A simple in-memory CRUD API for managing tasks, built with **FastAPI** as part of the FlyRank Backend Track Week 2, Assignment 1. This project walks through building a REST API from scratch: a hello-world server, a self-describing root endpoint, full CRUD on `/tasks`, and interactive docs via Swagger UI.

## Tech Stack

- **Language / Framework:** Python 3 + FastAPI
- **Server:** Uvicorn
- **Data store:** In-memory Python list (no database — resets on server restart)

## Project Structure

```
.
├── README.md
├── .gitignore
└── first-api/
    └── main.py
```

## Setup & Running Locally

1. Clone the repository:
   ```bash
   git clone https://github.com/Swikar-2468/flyrank.git
   cd flyrank/first-api
   ```
2. Create and activate a virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate   # on Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install fastapi uvicorn
   ```
4. Start the server:
   ```bash
   uvicorn main:app --reload
   ```
5. The API will be running at `http://localhost:8000`.

## Endpoints

| Method | Endpoint      | Description                              | Success | Error |
|--------|---------------|-------------------------------------------|---------|-------|
| GET    | `/`           | API info (name, version, endpoints)       | 200     | —     |
| GET    | `/health`     | Health check                              | 200     | —     |
| GET    | `/tasks`      | List all tasks                            | 200     | —     |
| GET    | `/tasks/{id}` | Get a single task by id                   | 200     | 404   |
| POST   | `/tasks`      | Create a new task                         | 201     | 400   |
| PUT    | `/tasks/{id}` | Update a task's title and/or done status  | 200     | 400 / 404 |
| DELETE | `/tasks/{id}` | Delete a task                             | 204     | 404   |

Each task object has the shape:
```json
{
  "id": 1,
  "title": "flyrank assignment 1",
  "done": true
}
```

---

## Stage 0 — Hello, Server

Started the server and confirmed it responds on `localhost:8000`.

**Checkpoint:** `curl -i http://localhost:8000/` returns status `200` and the hello message.

![Stage 1 Screenshot](first-api/screenshots/helloserver.png)

## Stage 1 — First Real Endpoint

Added `GET /` (API description) and `GET /health` (health check).

**Checkpoint:** both URLs return JSON in the browser and via curl.

<!-- > 📸 **[PLACEHOLDER: Stage 1 screenshot]**
> Paste a screenshot showing `GET /` returning `{"name": "Task API", "version": "1.0", "endpoints": ["/tasks"]}` and `GET /health` returning `{"status": "ok"}` — either from the browser or from `curl`. -->
![Stage 1 Screenshot](first-api/screenshots/taskapi.png)
### Health Check
![Stage 1 Screenshot](first-api/screenshots/health.png)


## Stage 2 — Read: List and Single Task

Added an in-memory list of 3 example tasks, plus `GET /tasks` (list all) and `GET /tasks/{id}` (single task, with a `404` for an id that doesn't exist).

**Checkpoint:**
- `curl -i http://localhost:8000/tasks/1` → `200` + one task

![Stage 2 Screenshot](first-api/screenshots/taskbyid.png)

- `curl -i http://localhost:8000/tasks/99` → `404` + error JSON

![Stage 2 Screenshot](first-api/screenshots/taskerror.png)

<!-- > 📸 **[PLACEHOLDER: Stage 2 screenshot]**
> Paste a screenshot showing both curl calls side by side: a valid id returning `200` with the task JSON, and an invalid id (e.g. `99`) returning `404` with the error message. -->

## swaggerui version

![Stage 2 Screenshot](first-api/screenshots/getalltask.png)


## Stage 3 — Create: POST a New Task

Added `POST /tasks`, which assigns the next id, defaults `done` to `false`, and validates that `title` is present (returns `400` if missing/empty).

**Checkpoint:**
```bash
curl -i -X POST http://localhost:8000/tasks -H "Content-Type: application/json" -d '{"title":"Buy milk"}'
```
returns `201` + the new task, and a follow-up `GET /tasks` shows it in the list. Posting `{}` returns `400`.

<!-- > 📸 **[PLACEHOLDER: Stage 3 screenshot]**
> Paste a screenshot showing: (1) the POST request with a valid title returning `201` and the created task, (2) a `GET /tasks` afterward showing the new task in the list, and (3) a POST with an empty body `{}` returning `400`. -->

![Stage 3 Screenshot](first-api/screenshots/posttask.png)
![Stage 3 Screenshot](first-api/screenshots/posttaskerror.png)


## swaggerui version
![Stage 3 Screenshot](first-api/screenshots/taskpost.png)

## Stage 4 — Update & Delete

Added `PUT /tasks/{id}` (update title and/or done, `404` for unknown id, `400` for an empty/invalid body) and `DELETE /tasks/{id}` (removes the task, returns `204` with no body, `404` for unknown id).

**Checkpoint:** create a task, update it, mark it done, delete it, and confirm with `GET /tasks` — all via curl, all with the correct status codes (`201`, `200`, `204`, `404`).

<!-- > 📸 **[PLACEHOLDER: Stage 4 screenshot]**
> Paste a screenshot walking through the full CRUD flow: create → update (`200`) → mark done (`200`) → delete (`204`) → final `GET /tasks` confirming the task is gone. -->

![Stage 4 Screenshot](first-api/screenshots/taskupdate.png)

## swaggerui version
![Stage 3 Screenshot](first-api/screenshots/updatetask.png)


### Task Delete

![Stage 4 Screenshot](first-api/screenshots/taskdelete.png)

## swaggerui version
![Stage 4 Screenshot](first-api/screenshots/deletetask.png)

At this point the API supports full CRUD — the foundation of virtually every backend service.

---

## Stage 5 — See It: Swagger UI

FastAPI automatically generates interactive API documentation from the code.

Visit `http://localhost:8000/docs` to view and try out every endpoint from the browser.

<!-- > 📸 **[PLACEHOLDER: Swagger UI screenshot]**
> Paste a screenshot of the Swagger UI page (`/docs`) showing the list of endpoints, and optionally a second screenshot showing a "Try it out" request/response for one of the endpoints. -->

![Stage 5 Screenshot](first-api/screenshots/ui.png)
## Notes

- Data is stored **in memory only** — restarting the server resets tasks back to the 3 seeded examples.
- Status codes used follow standard REST conventions: `200` OK, `201` Created, `204` No Content, `400` Bad Request, `404` Not Found.



