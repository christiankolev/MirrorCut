"""Datenbank: Engine, Session, Tabellen anlegen."""
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from app.core.config import DATABASE_URL
from app.models.base import Base
from app.models.asset import Asset  # noqa: F401 – damit Tabelle erstellt wird

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db():
    """Session für Request – in FastAPI mit Depends(get_db) nutzen."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """Tabellen anlegen (beim App-Start)."""
    Base.metadata.create_all(bind=engine)
