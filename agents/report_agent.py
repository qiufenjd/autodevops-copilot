from __future__ import annotations

from pathlib import Path

from models import ReviewState
from services.report_writer import write_markdown_report


class ReportAgent:
    name = "Report Agent"

    def run(self, state: ReviewState, output_path: str | Path) -> Path:
        return write_markdown_report(state, output_path)
