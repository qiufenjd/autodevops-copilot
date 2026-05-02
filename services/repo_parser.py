from __future__ import annotations

from pathlib import Path

from models import FileSnapshot, RepoSnapshot

TEXT_EXTENSIONS = {
    ".py", ".toml", ".txt", ".md", ".yaml", ".yml", ".json", ".ini", ".cfg", ".env", ".example",
    ".html", ".css", ".js", ".ts", ".dockerfile"
}
IGNORE_DIRS = {".git", "venv", ".venv", "__pycache__", ".pytest_cache", "node_modules", "dist", "build"}
MAX_FILE_SIZE = 80_000


def detect_language(path: Path) -> str:
    suffix = path.suffix.lower()
    return {
        ".py": "python",
        ".md": "markdown",
        ".json": "json",
        ".yaml": "yaml",
        ".yml": "yaml",
        ".toml": "toml",
        ".html": "html",
        ".css": "css",
        ".js": "javascript",
        ".ts": "typescript",
    }.get(suffix, "text")


def should_read(path: Path) -> bool:
    if any(part in IGNORE_DIRS for part in path.parts):
        return False
    if path.name in {"Dockerfile", ".env.example"}:
        return True
    if path.suffix.lower() in TEXT_EXTENSIONS:
        return True
    return False


def estimate_tokens(text: str) -> int:
    # Conservative rough estimate. Code usually has fewer than 4 chars/token,
    # but this is good enough for planning/reporting.
    return max(1, len(text) // 3)


def scan_repository(repo_path: str | Path) -> RepoSnapshot:
    root = Path(repo_path).expanduser().resolve()
    if not root.exists() or not root.is_dir():
        raise FileNotFoundError(f"Repository path does not exist or is not a directory: {root}")

    files: list[FileSnapshot] = []
    dependency_files: list[str] = []
    test_files: list[str] = []
    python_files: list[str] = []
    framework_hints: set[str] = set()
    total_tokens = 0

    for path in sorted(root.rglob("*")):
        if not path.is_file() or not should_read(path):
            continue
        try:
            size = path.stat().st_size
            if size > MAX_FILE_SIZE:
                continue
            content = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue

        rel = str(path.relative_to(root))
        lang = detect_language(path)
        files.append(FileSnapshot(path=rel, language=lang, size=size, content=content))
        total_tokens += estimate_tokens(content)

        lower_name = path.name.lower()
        if lower_name in {"requirements.txt", "pyproject.toml", "poetry.lock", "pipfile", "setup.py"}:
            dependency_files.append(rel)
        if rel.endswith(".py"):
            python_files.append(rel)
        if "test" in lower_name or "/tests/" in rel.replace("\\", "/"):
            test_files.append(rel)

        lowered = content.lower()
        if "fastapi" in lowered:
            framework_hints.add("FastAPI")
        if "flask" in lowered:
            framework_hints.add("Flask")
        if "django" in lowered:
            framework_hints.add("Django")
        if "sqlalchemy" in lowered:
            framework_hints.add("SQLAlchemy")
        if "apscheduler" in lowered or "schedule" in lowered:
            framework_hints.add("Scheduled jobs")

    return RepoSnapshot(
        root=root,
        files=files,
        dependency_files=dependency_files,
        test_files=test_files,
        python_files=python_files,
        framework_hints=sorted(framework_hints),
        estimated_tokens=total_tokens,
    )
