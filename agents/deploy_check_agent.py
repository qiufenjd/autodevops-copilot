from __future__ import annotations

from models import Finding, RepoSnapshot


class DeployCheckAgent:
    name = "Deploy Check Agent"

    def run(self, repo: RepoSnapshot) -> list[Finding]:
        checks: list[Finding] = []
        file_names = {file.path.lower() for file in repo.files}
        all_content = "\n".join(file.content.lower() for file in repo.files)

        if ".env.example" not in file_names:
            checks.append(Finding(
                severity="medium",
                title="Missing .env.example",
                file=".env.example",
                details="A deployment reviewer cannot see which environment variables are required.",
                recommendation="Add .env.example with required keys and safe placeholder values.",
            ))

        if "uvicorn" not in all_content and "gunicorn" not in all_content:
            checks.append(Finding(
                severity="low",
                title="Startup command not documented",
                file="README.md / Dockerfile",
                details="No obvious ASGI/WSGI startup command was detected.",
                recommendation="Document production startup command in README, Dockerfile, or deployment docs.",
            ))

        if "asia/shanghai" not in all_content and "timezone" in all_content:
            checks.append(Finding(
                severity="medium",
                title="Timezone configuration should be explicit",
                file="configuration",
                details="Timezone-related logic exists, but Asia/Shanghai was not detected in scanned text.",
                recommendation="Set project timezone explicitly and use timezone-aware datetime objects.",
            ))

        if "secret_key" in all_content and "os.getenv" not in all_content:
            checks.append(Finding(
                severity="high",
                title="Secret key may be hardcoded",
                file="configuration",
                details="secret_key appears in repository content without obvious environment lookup.",
                recommendation="Load secrets from environment variables or a secret manager.",
            ))

        return checks
