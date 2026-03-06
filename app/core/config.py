"""Zentrale Konfiguration – Umgebungsvariablen."""
import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

# Basisordner für alle Medien (Uploads, Previews, Finals)
STORAGE_ROOT = Path(os.getenv("STORAGE_ROOT", "./storage")).resolve()

# PostgreSQL
POSTGRES_HOST = os.getenv("POSTGRES_HOST", "localhost")
POSTGRES_PORT = os.getenv("POSTGRES_PORT", "5432")
POSTGRES_USER = os.getenv("POSTGRES_USER", "mirrorcut")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", "changeme")
POSTGRES_DB = os.getenv("POSTGRES_DB", "mirrorcut")

DATABASE_URL = (
    f"postgresql://{POSTGRES_USER}:{POSTGRES_PASSWORD}"
    f"@{POSTGRES_HOST}:{POSTGRES_PORT}/{POSTGRES_DB}"
)


def get_uploads_dir() -> Path:
    """Pfad zu storage/uploads/."""
    d = STORAGE_ROOT / "uploads"
    d.mkdir(parents=True, exist_ok=True)
    return d
