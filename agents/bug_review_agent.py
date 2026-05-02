from __future__ import annotations

import re

from models import Finding, RepoSnapshot


class BugReviewAgent:
    name = "Bug Review Agent"

    def run(self, repo: RepoSnapshot) -> list[Finding]:
        findings: list[Finding] = []

        for file in repo.files:
            if file.language != "python":
                continue
            content = file.content
            lowered = content.lower()

            if "except:" in content or "except Exception" in content:
                findings.append(Finding(
                    severity="medium",
                    title="Broad exception handling may hide production errors",
                    file=file.path,
                    details="The file contains broad exception handling. This can hide root causes and make automated debugging harder.",
                    recommendation="Catch specific exceptions, log structured context, and return safe error messages.",
                ))

            if re.search(r"datetime\.now\(\)|datetime\.utcnow\(\)", content):
                findings.append(Finding(
                    severity="medium",
                    title="Naive datetime usage detected",
                    file=file.path,
                    details="Naive datetime calls can cause timezone bugs in scheduled jobs, reports, and deployment checks.",
                    recommendation="Use timezone-aware datetime objects, for example datetime.now(ZoneInfo('Asia/Shanghai')).",
                ))

            if "password" in lowered and ("print(" in lowered or "logger" in lowered):
                findings.append(Finding(
                    severity="high",
                    title="Potential credential logging risk",
                    file=file.path,
                    details="The file references password-like fields and logging/printing in the same module.",
                    recommendation="Ensure secrets, passwords, tokens, cookies, and verification codes are never logged.",
                ))

            if "token" in lowered and ".env" not in file.path.lower() and "os.getenv" not in content and "settings" not in lowered:
                findings.append(Finding(
                    severity="medium",
                    title="Token handling should be centralized",
                    file=file.path,
                    details="Token-like logic appears outside a centralized configuration or secret-management layer.",
                    recommendation="Move token configuration to environment variables or a dedicated settings module.",
                ))

            if "requests." in content and "timeout=" not in content:
                findings.append(Finding(
                    severity="medium",
                    title="HTTP request without timeout",
                    file=file.path,
                    details="Outbound HTTP calls without timeout can hang workers and scheduled jobs.",
                    recommendation="Set explicit connect/read timeouts for all network calls.",
                ))

            if "@app.post" in content or "@router.post" in content:
                if "pydantic" not in lowered and "basemodel" not in lowered:
                    findings.append(Finding(
                        severity="medium",
                        title="POST endpoint may lack schema validation",
                        file=file.path,
                        details="A POST route was detected, but local heuristics did not find Pydantic request models in the same file.",
                        recommendation="Use Pydantic models for request validation and documented API contracts.",
                    ))

            if "schedule" in lowered or "cron" in lowered or "apscheduler" in lowered:
                if "lock" not in lowered and "redis" not in lowered:
                    findings.append(Finding(
                        severity="medium",
                        title="Scheduled task may need duplicate-run protection",
                        file=file.path,
                        details="Scheduled jobs can run concurrently after restarts or multi-worker deployment.",
                        recommendation="Use a distributed lock, idempotency key, or database status transition to prevent duplicate execution.",
                    ))

        if not repo.test_files:
            findings.append(Finding(
                severity="high",
                title="No tests detected",
                file="tests/",
                details="No test files were detected. This increases regression risk during automated patch generation.",
                recommendation="Add pytest coverage for auth, critical APIs, scheduled jobs, configuration loading, and error paths.",
            ))

        if not repo.dependency_files:
            findings.append(Finding(
                severity="medium",
                title="Dependency manifest not detected",
                file="requirements.txt / pyproject.toml",
                details="No dependency manifest was detected, which makes reproducible deployment difficult.",
                recommendation="Add requirements.txt or pyproject.toml and pin production dependencies.",
            ))

        return findings
