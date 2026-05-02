from __future__ import annotations

from config import get_settings


class LLMClient:
    """Optional OpenAI wrapper.

    The repository can run without an API key. This wrapper exists so the
    architecture demonstrates a real LLM-backed agent path while keeping the
    demo executable in local heuristic mode.
    """

    def __init__(self) -> None:
        self.settings = get_settings()
        self.enabled = bool(self.settings.use_llm and self.settings.openai_api_key)

    def complete(self, system: str, user: str) -> str:
        if not self.enabled:
            return ""
        try:
            from openai import OpenAI

            client = OpenAI(api_key=self.settings.openai_api_key)
            response = client.chat.completions.create(
                model=self.settings.openai_model,
                messages=[
                    {"role": "system", "content": system},
                    {"role": "user", "content": user},
                ],
            )
            return response.choices[0].message.content or ""
        except Exception as exc:  # pragma: no cover - external service path
            return f"LLM call failed and local mode should continue. Error: {exc}"
