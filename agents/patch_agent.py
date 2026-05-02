from __future__ import annotations

from models import Finding, PatchSuggestion


class PatchAgent:
    name = "Patch Agent"

    def run(self, findings: list[Finding]) -> list[PatchSuggestion]:
        patches: list[PatchSuggestion] = []
        for finding in findings[:12]:
            if "Naive datetime" in finding.title:
                change = "Replace datetime.now() with timezone-aware datetime.now(ZoneInfo('Asia/Shanghai')); add from zoneinfo import ZoneInfo."
            elif "HTTP request without timeout" in finding.title:
                change = "Add timeout=(5, 30) to the outbound request and handle requests.Timeout explicitly."
            elif "No tests" in finding.title:
                change = "Create tests/test_smoke.py with API smoke tests and configuration-loading tests."
            elif "exception" in finding.title.lower():
                change = "Replace broad except blocks with specific exception classes and structured logging."
            elif "schema validation" in finding.title.lower():
                change = "Create a Pydantic BaseModel request schema and use it as the endpoint parameter."
            elif "duplicate-run" in finding.title.lower():
                change = "Add an idempotency check or lock before running the scheduled task."
            else:
                change = finding.recommendation

            patches.append(PatchSuggestion(
                file=finding.file,
                title=f"Suggested fix for: {finding.title}",
                reason=finding.details,
                suggested_change=change,
            ))
        return patches
