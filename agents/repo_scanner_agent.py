from __future__ import annotations

from models import RepoSnapshot
from services.repo_parser import scan_repository


class RepoScannerAgent:
    name = "Repo Scanner Agent"

    def run(self, repo_path: str) -> RepoSnapshot:
        return scan_repository(repo_path)
