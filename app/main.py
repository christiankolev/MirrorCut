"""
MirrorCut – FastAPI-Einstieg. Health + Upload-Route + DB.
"""
import sys
from contextlib import asynccontextmanager

print("MirrorCut: Lade App...", flush=True)
sys.stdout.flush()

from fastapi import FastAPI
from fastapi.responses import RedirectResponse

from app.api.routes import router
from app.core.database import init_db

print("MirrorCut: Router geladen.", flush=True)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Beim Start: Tabellen anlegen (falls nicht vorhanden)."""
    init_db()
    yield
    # Beim Shutdown: nichts nötig


app = FastAPI(title="MirrorCut", version="0.1.0", lifespan=lifespan)
app.include_router(router)


@app.get("/")
def root():
    """Startseite → Weiterleitung zu Swagger."""
    return RedirectResponse(url="/docs")
