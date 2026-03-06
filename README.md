# MirrorCut

Self-Hosted AI-Video-Cutter – privates Webtool für Rohvideo → Kandidaten → Preview → Freigabe → Final-Render (9:16 MP4).

**Leitsatz:** LLM denkt, FFmpeg schneidet.

## Projektstruktur

```
MirrorCut/
  app/
    api/          # HTTP-Router, Endpoints
    core/         # Config, DB, Redis
    models/       # SQLAlchemy-Modelle
    schemas/      # Pydantic-Schemas
    services/     # Business-Logik, Storage, FFmpeg
    workers/      # Hintergrund-Jobs (Transkription, Render)
    templates/    # Server-seitige UI-Vorlagen
  scripts/        # Hilfsskripte, Migrationen
  storage/        # Lokaler Dateispeicher
    uploads/      # Rohvideos
    references/   # Referenzclips, B-Roll
    previews/    # Vorschau-Videos
    finals/      # Finale MP4-Exporte
  docker/         # Zusätzliche Docker-Konfiguration
  tests/
  docs/
  .env            # Umgebungsvariablen (aus .env.example kopieren)
  docker-compose.yml
  Dockerfile
```

## Voraussetzungen

- **Lokal:** Python 3.11, Docker & Docker Compose
- **VPS:** Docker & Docker Compose (später)

**Neuer PC?** → Siehe [docs/SETUP-ANDERER-PC.md](docs/SETUP-ANDERER-PC.md) (Installation + Klonen).

## Lokal starten

1. `.env` anlegen (falls noch nicht vorhanden):
   ```bash
   copy .env.example .env
   ```
   Dann Werte in `.env` bei Bedarf anpassen.

2. Nur API (ohne DB/Redis) zum Testen:
   ```bash
   pip install -r requirements.txt
   uvicorn app.main:app --reload
   ```
   → http://localhost:8000/health

3. Mit PostgreSQL und Redis (Docker):
   ```bash
   docker compose up -d
   ```
   API: http://localhost:8000

## Nächste Schritte (Schlachtplan)

- **Arbeitspaket 1 & 2:** Health-Route ✓ (minimal), Upload-Route, Projekt anlegen, Assets in DB
- Danach: Storage-Layer, DB-Modelle, Job-Queue, Transkription, Ollama, Preview/Final-Render

## Lizenz

Privat / MIT (nach Bedarf anpassen)
