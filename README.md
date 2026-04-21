# TaskFlow — Eisenhower Matrix API

A full-stack task management application with JWT authentication and role-based access.

## 🚀 Features

### 🔐 Authentication
- User registration & login
- Password hashing (bcrypt)
- JWT-based authentication
- Role-based access (user, admin)

### 📋 Task Management
- Create, read, update, delete tasks
- Task status (pending, in_progress, completed)
- Eisenhower Matrix prioritization:
  - Do First
  - Schedule
  - Delegate
  - Eliminate

### 🛡️ Security
- JWT token validation
- Protected routes
- Input validation using Pydantic

### 📊 Admin Features
- Activity logs
- Admin-only delete access

### 🌐 Frontend
- Simple UI using HTML, CSS, JS
- Login/Register pages
- Dashboard with task management

---

## 🧑‍💻 Tech Stack

- Backend: FastAPI
- Database: SQLite (SQLAlchemy ORM)
- Auth: JWT + Passlib
- Frontend: Vanilla JS
- API Docs: Swagger (/docs)

📈 Scalability Notes
Modular structure (routes, models, schemas)
Can be extended to microservices
Add Redis caching for performance
Deploy with Docker for scalability
Use load balancer for high traffic

📌 Future Improvements
Add refresh tokens
Add pagination
Add search & filtering
Better UI (React/Next.js)
Deploy with Docker for scalability
Use load balancer for high traffic
 Future Improvements
Add refresh tokens
Add pagination
Add search & filtering
Better UI (React/Next.js)
