from __future__ import annotations

from models import RepoSnapshot


class ContextBuilderAgent:
    name = "Context Builder Agent"

    def run(self, repo: RepoSnapshot) -> str:
        important_files = []
        for file in repo.files:
            normalized = file.path.replace("\\", "/").lower()
            if (
                file.path in repo.dependency_files
                or normalized.endswith("main.py")
                or "config" in normalized
                or "auth" in normalized
                or "login" in normalized
                or "task" in normalized
                or "router" in normalized
                or "api" in normalized
                or "model" in normalized
                or "test" in normalized
            ):
                important_files.append(file.path)

        preview = important_files[:40]
        lines = [
            "The repository was scanned and converted into a review context pack.",
            f"Estimated context size: {repo.estimated_tokens:,} tokens.",
            f"Detected framework hints: {', '.join(repo.framework_hints) or 'none'}.",
            f"Important files selected for first-pass review: {', '.join(preview) or 'none'}.",
        ]
        if len(important_files) > len(preview):
            lines.append(f"Additional important files omitted from this summary: {len(important_files) - len(preview)}.")
        return "\n".join(lines)
