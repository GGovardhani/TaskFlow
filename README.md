TaskFlow — Eisenhower Matrix Task Management System
🚀 Overview

TaskFlow is a full-stack task management system built using FastAPI.
It includes secure authentication, role-based access control, and task prioritization using the Eisenhower Matrix.

The system is designed with scalability and modular backend architecture in mind.

✨ Features
🔐 Authentication & Authorization
User registration & login
Password hashing using bcrypt
JWT-based authentication
Role-based access control (User / Admin)
Protected API routes
📋 Task Management
Create, update, delete tasks
View tasks with filters (status, quadrant)
Task statuses:
Pending
In Progress
Completed
🧠 Eisenhower Matrix Prioritization

Tasks are categorized into:

🔴 Do First (Important & Urgent)
🔵 Schedule (Important, Not Urgent)
🟡 Delegate (Not Important, Urgent)
⚫ Eliminate (Not Important, Not Urgent)
📊 Admin Features
View activity logs
Delete any task
Monitor system activity
🌐 Frontend
Simple HTML/CSS/JS interface
Login & Register pages
Dashboard for task management
API integration with backend using fetch()
🏗️ Tech Stack
Backend
FastAPI
SQLAlchemy ORM
SQLite Database
JWT (python-jose)
Passlib (bcrypt)
Frontend
HTML
CSS
JavaScript (Vanilla)
📁 Project Structure
taskflow/
│
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── auth.py
│   └── routes/
│       ├── user.py
│       └── task.py
│
├── frontend/
│   ├── index.html
│   └── dashboard.html
│
├── .gitignore
└── README.md
⚙️ Setup Instructions
1. Clone repository
git clone https://github.com/your-username/taskflow.git
cd taskflow
2. Backend setup
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
3. Frontend setup

Simply open:

frontend/index.html
📡 API Documentation

Swagger UI available at:

http://127.0.0.1:8000/docs
🔐 Authentication Flow
User registers → receives JWT token
Token stored in localStorage
Token used in Authorization header
Backend validates token for protected routes
📈 Scalability Improvements (Important for evaluation)

This project is designed to scale in the following ways:

Modular route structure (easy to add new services)
Can be extended into microservices architecture
Redis caching can be added for performance optimization
Can be containerized using Docker
Can be deployed using load balancers for high traffic handling
🧪 Future Enhancements
Refresh token system
Pagination for tasks
Search & filtering optimization
React/Next.js frontend upgrade
Real-time updates (WebSockets)
👨‍💻 Author Note
This project was built as a backend-focused full-stack assignment to demonstrate:
Secure API design
Authentication systems
Scalable backend architecture
Basic frontend integration
