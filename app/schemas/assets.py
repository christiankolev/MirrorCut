"""Pydantic-Schemas für Assets (Upload-Antwort etc.)."""
from pydantic import BaseModel


class UploadResponse(BaseModel):
    """Antwort nach erfolgreichem Datei-Upload."""
    id: int
    path: str
    filename: str
    size_bytes: int
