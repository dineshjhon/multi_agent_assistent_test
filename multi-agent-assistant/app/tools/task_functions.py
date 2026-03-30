from app.db.db import SessionLocal
from app.db.models import Task
from datetime import datetime


def create_task(title: str):
    db = SessionLocal()
    try:
        task = Task(title=title)
        db.add(task)
        db.commit()
        return f"Task created: {title}"
    finally:
        db.close()


def list_tasks():
    db = SessionLocal()
    try:
        tasks = db.query(Task).all()
        return [{"id": t.id, "title": t.title, "status": t.status} for t in tasks]
    finally:
        db.close()


def     complete_task(task_id: int):
    db = SessionLocal()
    try:
        task = db.query(Task).filter(Task.id == task_id).first()
        if not task:
            return "Task not found"
        
        task.status = "completed"
        db.commit()
        return f"Task {task_id} marked as completed"
    finally:
        db.close()