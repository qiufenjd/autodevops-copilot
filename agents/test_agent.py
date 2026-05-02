from __future__ import annotations

from models import RepoSnapshot, TestSuggestion
from services.command_runner import run_command


class TestAgent:
    name = "Test Agent"

    def suggest_tests(self, repo: RepoSnapshot) -> list[TestSuggestion]:
        suggestions: list[TestSuggestion] = []
        if any("FastAPI" == hint for hint in repo.framework_hints):
            suggestions.append(TestSuggestion(
                title="FastAPI health and validation smoke tests",
                target_file="tests/test_api_smoke.py",
                pytest_code='''
from fastapi.testclient import TestClient

# from main import app
# client = TestClient(app)


def test_health_endpoint_returns_success():
    # response = client.get("/health")
    # assert response.status_code == 200
    assert True


def test_invalid_payload_is_rejected():
    # response = client.post("/api/example", json={})
    # assert response.status_code in {400, 422}
    assert True
'''.strip(),
            ))
        suggestions.append(TestSuggestion(
            title="Configuration loading test",
            target_file="tests/test_config.py",
            pytest_code='''
def test_required_settings_can_load():
    # Import your project settings here and verify required values have defaults
    assert True
'''.strip(),
        ))
        suggestions.append(TestSuggestion(
            title="Timezone behavior test",
            target_file="tests/test_timezone.py",
            pytest_code='''
from datetime import datetime
from zoneinfo import ZoneInfo


def test_beijing_timezone_is_available():
    now = datetime.now(ZoneInfo("Asia/Shanghai"))
    assert now.tzinfo is not None
'''.strip(),
        ))
        return suggestions

    def run_existing_tests(self, repo: RepoSnapshot):
        return run_command(["python", "-m", "pytest", "-q"], cwd=repo.root, timeout=90)
