# MirrorCut – So testest du die API

## Voraussetzung

- Python 3.11
- Abhängigkeiten: `pip install -r requirements.txt`

## 1. API starten (PowerShell)

Im Projektordner zuerst wechseln, dann starten (in PowerShell **kein** `&&` verwenden):

```powershell
cd C:\Users\chris\MirrorCut
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Wenn es ewig lädt oder hängt, siehe **Abschnitt „Lädt zu lange / funktioniert nicht“** unten.

## 2. Im Browser

- **Swagger:** http://localhost:8000/docs  
- **Health:** http://localhost:8000/health → `{"status":"ok"}`

## 3. Upload testen (Swagger)

1. http://localhost:8000/docs öffnen  
2. **POST /assets/upload** → „Try it out“  
3. Datei wählen → „Execute“  
4. Datei liegt unter `storage/uploads/`

---

## Lädt zu lange / funktioniert nicht

### A) Minimal-Test (ohne unsere App)

Nur prüfen, ob Uvicorn überhaupt startet:

```powershell
cd C:\Users\chris\MirrorCut
python run_simple.py
```

- Wenn du schnell **„Starte Uvicorn (minimal)...“** und **„Uvicorn running on http://127.0.0.1:8080“** siehst: Uvicorn geht. Dann liegt es an der MirrorCut-App (z. B. Imports).  
- Wenn auch das ewig läuft: Uvicorn oder Umgebung (Antivirus, anderer Prozess auf dem Port).

Im Minimal-Test erreichst du Health unter: **http://localhost:8080/health**

### B) Anderen Port probieren

Port 8000 könnte blockiert sein:

```powershell
uvicorn app.main:app --reload --host 127.0.0.1 --port 8080
```

Dann: http://localhost:8080/docs und http://localhost:8080/health

### C) Wo hängt es?

Wenn du die MirrorCut-App startest (`uvicorn app.main:app ...`), erscheinen zwei Zeilen:

- **„MirrorCut: Lade App...“** → Imports laufen.  
- **„MirrorCut: Router geladen.“** → App ist fertig geladen.

Wenn du nur die erste Zeile siehst und es dann hängt, hängt ein Import (z. B. `dotenv`, `path`, oder ein anderes Modul). Sag mir dann genau, welche Zeile zuletzt kam.

### D) Antivirus / Windows Defender

Manchmal verzögert Antivirus den Start. Kurz deaktivieren oder den Ordner `C:\Users\chris\MirrorCut` als Ausnahme hinzufügen und erneut starten.
