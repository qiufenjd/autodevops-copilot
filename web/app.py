from __future__ import annotations

import tempfile
from pathlib import Path

from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from main import run_review

app = FastAPI(title="AutoDevOps Copilot Dashboard")
BASE_DIR = Path(__file__).resolve().parent
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))


@app.get("/", response_class=HTMLResponse)
def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "report": None, "error": None})


@app.post("/review", response_class=HTMLResponse)
def review(request: Request, repo_path: str = Form(...), run_tests: bool = Form(False)):
    try:
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "report.md"
            report_path = run_review(repo_path, str(output), run_tests=run_tests)
            report = report_path.read_text(encoding="utf-8")
        return templates.TemplateResponse("index.html", {"request": request, "report": report, "error": None})
    except Exception as exc:
        return templates.TemplateResponse("index.html", {"request": request, "report": None, "error": str(exc)})
