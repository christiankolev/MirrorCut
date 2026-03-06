"""
Minimaler Test: Nur FastAPI, keine App-Imports.
Start: python run_simple.py
Wenn das schnell läuft, liegt das Problem in den App-Imports.
"""
print("Starte Uvicorn (minimal)...")
from fastapi import FastAPI
app = FastAPI()
@app.get("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    import uvicorn
    # Port 8080 falls 8000 blockiert ist
    uvicorn.run(app, host="127.0.0.1", port=8080)
