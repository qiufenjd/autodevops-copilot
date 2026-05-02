from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass
class FileSnapshot:
    path: str
    language: str
    size: int
    content: str


@dataclass
class RepoSnapshot:
    root: Path
    files: list[FileSnapshot]
    dependency_files: list[str] = field(default_factory=list)
    test_files: list[str] = field(default_factory=list)
    python_files: list[str] = field(default_factory=list)
    framework_hints: list[str] = field(default_factory=list)
    estimated_tokens: int = 0


@dataclass
class Finding:
    severity: str
    title: str
    file: str
    details: str
    recommendation: str


@dataclass
class PatchSuggestion:
    file: str
    title: str
    reason: str
    suggested_change: str


@dataclass
class TestSuggestion:
    title: str
    target_file: str
    pytest_code: str


@dataclass
class CommandResult:
    command: str
    exit_code: int
    stdout: str
    stderr: str


@dataclass
class ReviewState:
    repo: RepoSnapshot
    context_summary: str = ""
    findings: list[Finding] = field(default_factory=list)
    patches: list[PatchSuggestion] = field(default_factory=list)
    tests: list[TestSuggestion] = field(default_factory=list)
    deploy_checks: list[Finding] = field(default_factory=list)
    command_results: list[CommandResult] = field(default_factory=list)
    token_usage_notes: dict[str, Any] = field(default_factory=dict)
