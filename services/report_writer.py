from __future__ import annotations

from datetime import datetime
from pathlib import Path

from config import get_settings
from models import ReviewState


def write_markdown_report(state: ReviewState, output_path: str | Path) -> Path:
    settings = get_settings()
    output = Path(output_path).expanduser().resolve()
    output.parent.mkdir(parents=True, exist_ok=True)

    lines: list[str] = []
    lines.append("# AutoDevOps Copilot Review Report")
    lines.append("")
    lines.append(f"Generated at: {datetime.now().isoformat(timespec='seconds')}")
    lines.append(f"Project timezone: {settings.project_timezone}")
    lines.append(f"Repository: `{state.repo.root}`")
    lines.append("")

    lines.append("## Repository Summary")
    lines.append("")
    lines.append(f"- Files scanned: {len(state.repo.files)}")
    lines.append(f"- Python files: {len(state.repo.python_files)}")
    lines.append(f"- Test files: {len(state.repo.test_files)}")
    lines.append(f"- Dependency files: {', '.join(state.repo.dependency_files) or 'Not detected'}")
    lines.append(f"- Framework hints: {', '.join(state.repo.framework_hints) or 'Not detected'}")
    lines.append(f"- Estimated repository context tokens: {state.repo.estimated_tokens:,}")
    lines.append("")

    lines.append("## Context Summary")
    lines.append("")
    lines.append(state.context_summary or "No context summary generated.")
    lines.append("")

    lines.append("## Findings")
    lines.append("")
    if state.findings:
        for idx, finding in enumerate(state.findings, 1):
            lines.append(f"### {idx}. [{finding.severity}] {finding.title}")
            lines.append(f"- File: `{finding.file}`")
            lines.append(f"- Details: {finding.details}")
            lines.append(f"- Recommendation: {finding.recommendation}")
            lines.append("")
    else:
        lines.append("No major findings detected by local heuristic review.")
        lines.append("")

    lines.append("## Patch Suggestions")
    lines.append("")
    if state.patches:
        for idx, patch in enumerate(state.patches, 1):
            lines.append(f"### {idx}. {patch.title}")
            lines.append(f"- File: `{patch.file}`")
            lines.append(f"- Reason: {patch.reason}")
            lines.append("```text")
            lines.append(patch.suggested_change)
            lines.append("```")
            lines.append("")
    else:
        lines.append("No patch suggestions generated.")
        lines.append("")

    lines.append("## Test Suggestions")
    lines.append("")
    if state.tests:
        for idx, test in enumerate(state.tests, 1):
            lines.append(f"### {idx}. {test.title}")
            lines.append(f"- Target: `{test.target_file}`")
            lines.append("```python")
            lines.append(test.pytest_code)
            lines.append("```")
            lines.append("")
    else:
        lines.append("No test suggestions generated.")
        lines.append("")

    lines.append("## Deployment Checks")
    lines.append("")
    if state.deploy_checks:
        for idx, check in enumerate(state.deploy_checks, 1):
            lines.append(f"### {idx}. [{check.severity}] {check.title}")
            lines.append(f"- File: `{check.file}`")
            lines.append(f"- Details: {check.details}")
            lines.append(f"- Recommendation: {check.recommendation}")
            lines.append("")
    else:
        lines.append("No deployment risks detected by local heuristic review.")
        lines.append("")

    lines.append("## Command Results")
    lines.append("")
    if state.command_results:
        for result in state.command_results:
            lines.append(f"### `{result.command}`")
            lines.append(f"Exit code: {result.exit_code}")
            if result.stdout:
                lines.append("```text")
                lines.append(result.stdout)
                lines.append("```")
            if result.stderr:
                lines.append("```text")
                lines.append(result.stderr)
                lines.append("```")
            lines.append("")
    else:
        lines.append("No commands executed.")
        lines.append("")

    lines.append("## Token Usage Notes")
    lines.append("")
    lines.append("This project intentionally uses a multi-agent long-context workflow. Legitimate token demand comes from repository scanning, cross-file reasoning, patch generation, test generation, and report writing.")
    lines.append("")
    for key, value in state.token_usage_notes.items():
        lines.append(f"- {key}: {value}")

    output.write_text("\n".join(lines), encoding="utf-8")
    return output
