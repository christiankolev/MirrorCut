"""API-Router: Health und Upload."""
from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.asset import Asset
from app.schemas.assets import UploadResponse
from app.services.storage import save_upload

router = APIRouter()


@router.get("/health")
def health():
    """Lebenszeichen der API – für Docker/Proxy und manuellen Check."""
    return {"status": "ok"}


@router.post("/assets/upload", response_model=UploadResponse)
async def upload_asset(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    """
    Datei hochladen → storage/uploads/ + Eintrag in der Datenbank.
    """
    if not file.filename:
        raise HTTPException(status_code=400, detail="Dateiname fehlt")
    content = await file.read()
    if not content:
        raise HTTPException(status_code=400, detail="Datei ist leer")
    path = save_upload(content, file.filename)
    asset = Asset(
        file_path=str(path),
        filename=path.name,
        size_bytes=len(content),
    )
    db.add(asset)
    db.commit()
    db.refresh(asset)
    return UploadResponse(
        id=asset.id,
        path=asset.file_path,
        filename=asset.filename,
        size_bytes=asset.size_bytes,
    )
