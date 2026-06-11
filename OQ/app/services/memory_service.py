from typing import List

from sqlalchemy.orm import Session

from app.database.database import SessionLocal
from app.models.memory import Memory


def add_memory(content: str, source: str) -> Memory:
    """Add a new memory record to the database."""
    db: Session = SessionLocal()
    try:
        memory = Memory(content=content, source=source)
        db.add(memory)
        db.commit()
        db.refresh(memory)
        return memory
    finally:
        db.close()


def get_all_memories() -> List[Memory]:
    """Return all stored memories."""
    db: Session = SessionLocal()
    try:
        return db.query(Memory).order_by(Memory.timestamp.asc()).all()
    finally:
        db.close()
