from __future__ import annotations

import subprocess
from pathlib import Path

from models import CommandResult


def run_command(command: list[str], cwd: str | Path, timeout: int = 60) -> CommandResult:
    try:
        proc = subprocess.run(
            command,
            cwd=str(cwd),
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
        return CommandResult(
            command=" ".join(command),
            exit_code=proc.returncode,
            stdout=proc.stdout[-8000:],
            stderr=proc.stderr[-8000:],
        )
    except Exception as exc:
        return CommandResult(
            command=" ".join(command),
            exit_code=999,
            stdout="",
            stderr=str(exc),
        )
