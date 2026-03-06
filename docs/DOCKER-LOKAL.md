# PostgreSQL und Redis lokal mit Docker Compose

## Voraussetzung

- **Docker Desktop** (oder Docker Engine + Docker Compose) installiert und gestartet.

## Starten (nur DB + Redis)

Im Projektordner:

```powershell
cd C:\Users\chris\MirrorCut
docker compose up -d
```

Es starten nur **PostgreSQL** und **Redis**. Die API läuft weiterhin mit `uvicorn` auf deinem PC (nicht im Container).

## Prüfen, ob es läuft

```powershell
docker compose ps
```

Erwartung: `mirrorcut-db` und `mirrorcut-redis` mit Status **running**.

## Verbindungswerte (für spätere API/Worker)

Aus deiner `.env` (bzw. `.env.example`):

| Service   | Host     | Port | User/DB   |
|----------|----------|------|-----------|
| PostgreSQL | localhost | 5432 | mirrorcut / DB: mirrorcut |
| Redis    | localhost | 6379 | -         |

- **PostgreSQL:** `postgresql://mirrorcut:changeme@localhost:5432/mirrorcut`
- **Redis:** `redis://localhost:6379/0`

## Optional: Verbindung testen

**PostgreSQL** (wenn `psql` installiert oder aus dem Container):

```powershell
docker compose exec db psql -U mirrorcut -d mirrorcut -c "SELECT 1;"
```

**Redis:**

```powershell
docker compose exec redis redis-cli ping
```

Erwartung: `PONG`

## Stoppen

```powershell
docker compose down
```

Daten in PostgreSQL bleiben erhalten (Volume `postgres_data`). Zum Löschen inkl. Daten: `docker compose down -v`.

## Später: Komplett-Stack (API + Worker in Docker)

Wenn du die API ebenfalls im Container laufen lassen willst:

```powershell
docker compose --profile app up -d
```

Dann laufen api, worker, db und redis.
