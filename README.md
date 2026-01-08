## 📌 FastAPI Task Management API

A simple, clean **RESTful backend API** for managing tasks.
Built for learning modern backend development with **FastAPI**, **SQLAlchemy**, and **automated tests**.

---

## 🚀 Features

* Create, read, update, delete tasks (CRUD)
* Persistent storage with SQLite
* Strong input validation with Pydantic
* Task status enforced via Enum (`open`, `done`)
* Automatic API documentation (Swagger)
* Fully tested with pytest (isolated in-memory DB)

---

## 🧱 Tech Stack

* **Python 3.10+**
* **FastAPI**
* **Uvicorn**
* **SQLAlchemy (ORM)**
* **SQLite**
* **Pydantic v2**
* **pytest + httpx**

---

## 📁 Project Structure

```
app/
 ├─ api/        # API routes
 ├─ db/         # database, sessions, dependencies
 ├─ models/     # SQLAlchemy models
 ├─ schemas/    # Pydantic schemas
 └─ main.py     # FastAPI application entry point
tests/
 ├─ conftest.py # test DB + dependency overrides
 └─ test_tasks.py
```

---

## ⚙️ Setup

### 1️⃣ Create virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

*(or install manually if no requirements.txt yet)*

---

## ▶️ Run the application

```bash
uvicorn app.main:app --reload
```

Open in browser:

* API Docs: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
* OpenAPI Spec: [http://127.0.0.1:8000/openapi.json](http://127.0.0.1:8000/openapi.json)

---

## 🔁 Example API Usage

### Create a task

```http
POST /tasks
```

```json
{
  "title": "Learn FastAPI"
}
```

### Update task status

```http
PUT /tasks/1
```

```json
{
  "status": "done"
}
```

---

## 🧪 Run Tests

```bash
pytest -q
```

✔ Uses an **in-memory SQLite database**
✔ Tests do not affect the production database

---

## 🧠 Learning Goals

This project demonstrates:

* REST API design
* ORM-based persistence
* Dependency Injection
* Automated testing
* Clean backend architecture

---

## 🔮 Possible Extensions

* Pagination & filtering
* Authentication (JWT)
* Alembic migrations
* Docker setup
* User management

---

## 📄 License

MIT (or your choice)

---