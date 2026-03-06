"""Storage-Layer: Dateien unter storage/ ablegen, Pfade zentral bauen."""
import uuid
from pathlib import Path

from app.core.config import get_uploads_dir


def save_upload(file_content: bytes, original_filename: str) -> Path:
    """
    Speichert eine hochgeladene Datei unter storage/uploads/.
    Eindeutiger Prefix + Originalname. Gibt absoluten Pfad zurück.
    """
    uploads_dir = get_uploads_dir()
    safe_name = Path(original_filename).name
    if not safe_name:
        safe_name = "upload"
    unique = f"{uuid.uuid4().hex[:12]}_{safe_name}"
    path = uploads_dir / unique
    path.write_bytes(file_content)
    return path
