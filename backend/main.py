from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import engine, Base
import models
from routes.user import router as auth_router
from routes.task import router as task_router

# ─── App Init ─────────────────────────────────────────────────

app = FastAPI(
    title="TaskFlow — Eisenhower Matrix API",
    description="""
A smart task management REST API built with FastAPI.

## Features
- 🔐 JWT Authentication with role-based access
- 🧠 Eisenhower Matrix task prioritization
- 📋 Full CRUD on tasks
- 📊 Activity logging (admin only)
- ✅ Input validation with Pydantic
    """,
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# ─── CORS ─────────────────────────────────────────────────────

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ─── DB Init ──────────────────────────────────────────────────

Base.metadata.create_all(bind=engine)

# ─── Routers ──────────────────────────────────────────────────

app.include_router(auth_router)
app.include_router(task_router)

# ─── Health Check ─────────────────────────────────────────────

@app.get("/health", tags=["Health"])
def health_check():
    return {
        "status": "ok",
        "service": "TaskFlow API",
        "feature": "Eisenhower Matrix Task Management"
    }