from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from database import get_db
from auth import get_current_user, require_admin
import models
import schemas

router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.post("", response_model=schemas.TaskResponse, status_code=201)
def create_task(
    task_data: schemas.TaskCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    task = models.Task(
        title=task_data.title,
        description=task_data.description,
        status=task_data.status,
        quadrant=task_data.quadrant,
        due_date=task_data.due_date,
        owner_id=current_user.id,
    )
    db.add(task)
    db.commit()
    db.refresh(task)

    log = models.ActivityLog(
        action="CREATE",
        detail=f"Task '{task.title}' created in quadrant {task.quadrant}",
        user_id=current_user.id,
        task_id=task.id,
    )
    db.add(log)
    db.commit()

    return task


@router.get("", response_model=List[schemas.TaskResponse])
def list_tasks(
    status: Optional[schemas.TaskStatus] = Query(None),
    quadrant: Optional[schemas.EisenhowerQuadrant] = Query(None),
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    query = db.query(models.Task)

    if current_user.role != models.UserRole.admin:
        query = query.filter(models.Task.owner_id == current_user.id)

    if status:
        query = query.filter(models.Task.status == status)
    if quadrant:
        query = query.filter(models.Task.quadrant == quadrant)

    return query.order_by(models.Task.created_at.desc()).all()


@router.get("/{task_id}", response_model=schemas.TaskResponse)
def get_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    if current_user.role != models.UserRole.admin and task.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Access denied")
    return task


@router.put("/{task_id}", response_model=schemas.TaskResponse)
def update_task(
    task_id: int,
    task_data: schemas.TaskUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    if current_user.role != models.UserRole.admin and task.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Access denied")

    update_data = task_data.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(task, key, value)

    db.commit()
    db.refresh(task)

    log = models.ActivityLog(
        action="UPDATE",
        detail=f"Task '{task.title}' updated",
        user_id=current_user.id,
        task_id=task.id,
    )
    db.add(log)
    db.commit()

    return task


@router.delete("/{task_id}", response_model=schemas.MessageResponse)
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(require_admin),
):
    task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    log = models.ActivityLog(
        action="DELETE",
        detail=f"Task '{task.title}' deleted by admin {current_user.username}",
        user_id=current_user.id,
        task_id=None,
    )
    db.add(log)
    db.commit()

    db.delete(task)
    db.commit()
    return {"message": f"Task {task_id} deleted successfully"}


@router.get("/logs/activity", response_model=List[schemas.ActivityLogResponse], tags=["Admin"])
def get_activity_logs(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(require_admin),
):
    return db.query(models.ActivityLog).order_by(models.ActivityLog.created_at.desc()).limit(100).all()