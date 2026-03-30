from app.db.db import SessionLocal
from app.db.models import Note


def create_note(content: str):
    db = SessionLocal()
    try:
        note = Note(content=content)
        db.add(note)
        db.commit()
        return "Note saved successfully"
    finally:
        db.close()


def list_notes():
    db = SessionLocal()
    try:
        notes = db.query(Note).all()
        return [{"id": n.id, "content": n.content} for n in notes]
    finally:
        db.close()