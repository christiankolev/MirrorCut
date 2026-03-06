# MirrorCut – Python 3.11, FastAPI, Worker
FROM python:3.11-slim

WORKDIR /app

# System-Abhängigkeiten (FFmpeg, Build-Tools für ggf. Python-Pakete)
RUN apt-get update && apt-get install -y --no-install-recommends \
    ffmpeg \
    && rm -rf /var/lib/apt/lists/*

# Python-Abhängigkeiten
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Default: FastAPI starten
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
