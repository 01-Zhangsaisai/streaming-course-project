from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from pathlib import Path
import json

BASE_DIR = Path(__file__).resolve().parent
STATE_FILE = BASE_DIR.parent / "state.json"
INDEX_HTML = BASE_DIR / "static" / "index.html"

app = FastAPI(title="Streaming Metrics API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"status": "ok", "message": "Streaming Web API is running"}

@app.get("/metrics")
def get_metrics():
    if not STATE_FILE.exists():
        return {"status": "waiting"}
    return json.loads(STATE_FILE.read_text(encoding="utf-8"))

@app.get("/ui", response_class=HTMLResponse)
def ui():
    return INDEX_HTML.read_text(encoding="utf-8")
