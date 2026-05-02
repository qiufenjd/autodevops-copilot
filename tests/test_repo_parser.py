from pathlib import Path

from services.repo_parser import scan_repository


def test_scan_repository_detects_python_file(tmp_path: Path):
    (tmp_path / "main.py").write_text("from fastapi import FastAPI\napp = FastAPI()\n", encoding="utf-8")
    repo = scan_repository(tmp_path)
    assert repo.python_files == ["main.py"]
    assert "FastAPI" in repo.framework_hints
