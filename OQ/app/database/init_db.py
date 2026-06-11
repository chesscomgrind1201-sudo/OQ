from app.database.database import Base, engine
from app.models.memory import Memory


def init_db() -> None:
    """Create all database tables for OQ."""
    Base.metadata.create_all(bind=engine)
