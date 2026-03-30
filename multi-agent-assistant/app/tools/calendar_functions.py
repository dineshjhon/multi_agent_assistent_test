from app.db.db import SessionLocal
from app.db.models import Event
from datetime import datetime


def create_event(title: str, event_time: str):
    db = SessionLocal()
    try:
        event = Event(
            title=title,
            event_time=datetime.fromisoformat(event_time)
        )
        db.add(event)
        db.commit()
        return f"Event scheduled: {title}"
    finally:
        db.close()


def list_events():
    db = SessionLocal()
    try:
        events = db.query(Event).all()
        return [
            {
                "id": e.id,
                "title": e.title,
                "time": e.event_time.isoformat()
            }
            for e in events
        ]
    finally:
        db.close()