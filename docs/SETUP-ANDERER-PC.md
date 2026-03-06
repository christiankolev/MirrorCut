# MirrorCut auf einem anderen PC einrichten

Kurze Anleitung, um das Projekt von GitHub zu klonen und lokal weiterzuentwickeln.

---

## 1. Auf dem neuen PC installieren

| Was | Wofür |
|-----|--------|
| **Python 3.11** | https://www.python.org/downloads/ – bei Installation "Add Python to PATH" aktivieren |
| **Git** | https://git-scm.com/download/win |
| **Docker Desktop** | https://www.docker.com/products/docker-desktop/ (für PostgreSQL + Redis) |

---

## 2. Projekt von GitHub holen

```powershell
cd C:\Users\chris   # oder ein anderer Ordner
git clone https://github.com/christiankolev/MirrorCut.git
cd MirrorCut
```

---

## 3. Python-Umgebung

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

(Falls PowerShell das Ausführen von Skripten verbietet: `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`)

---

## 4. Umgebungsvariablen

```powershell
copy .env.example .env
```

Die Standardwerte in `.env` reichen für lokale Entwicklung (PostgreSQL auf localhost:5432, Redis auf localhost:6379).

---

## 5. PostgreSQL und Redis starten (Docker)

```powershell
docker compose up -d
docker compose ps
```

Beide Container (mirrorcut-db, mirrorcut-redis) sollten **running** sein.

---

## 6. API starten

```powershell
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Im Browser: **http://localhost:8000/docs** (Swagger) und **http://localhost:8000/health**.

---

## Kurz-Checkliste

- [ ] Python 3.11, Git, Docker Desktop installiert  
- [ ] `git clone` → Projektordner  
- [ ] `python -m venv .venv` → aktivieren → `pip install -r requirements.txt`  
- [ ] `.env` aus `.env.example` kopiert  
- [ ] `docker compose up -d`  
- [ ] `uvicorn app.main:app --reload --host 127.0.0.1 --port 8000`  
- [ ] http://localhost:8000/docs im Browser öffnen  

Danach kannst du wie gewohnt in Cursor (oder einer anderen IDE) im Ordner `MirrorCut` weiterprogrammieren.
