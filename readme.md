# ProjectPulse

ProjectPulse is a production-style backend API built with FastAPI that demonstrates
clean architecture, authentication, and authorization using JWT.

## 🚀 Features
- JWT-based authentication
- User registration & login
- Projects and tasks management
- Ownership-based authorization
- Clean layered architecture (Router → Service → Repository)
- PostgreSQL + SQLAlchemy ORM

## 🏗 Architecture
The project follows a layered architecture:

API (FastAPI routers)
→ Service layer (business logic)
→ Repository layer (database access)
→ PostgreSQL

## 🧩 Domain Model
User → Project → Task

- A user owns multiple projects
- A project contains multiple tasks
- Only owners can modify their projects and tasks

## 🔐 Authentication
- Passwords are hashed using bcrypt
- JWT access tokens are used for authentication
- Protected routes require `Authorization: Bearer <token>`

## 📦 Tech Stack
- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- JWT (python-jose)
- Passlib (bcrypt)

## ▶️ Running Locally

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload


## Folder Structure Snapshot
app/
├── api/            # HTTP routes
├── services/       # Business logic
├── repositories/   # DB access
├── models/         # ORM models
├── core/           # Security & dependencies
├── db/             # DB session & init