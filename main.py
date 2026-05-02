from __future__ import annotations

import argparse
from pathlib import Path

from agents.bug_review_agent import BugReviewAgent
from agents.context_builder_agent import ContextBuilderAgent
from agents.deploy_check_agent import DeployCheckAgent
from agents.patch_agent import PatchAgent
from agents.repo_scanner_agent import RepoScannerAgent
from agents.report_agent import ReportAgent
from agents.test_agent import TestAgent
from models import ReviewState


def run_review(repo_path: str, output_path: str, run_tests: bool = False) -> Path:
    repo = RepoScannerAgent().run(repo_path)
    state = ReviewState(repo=repo)

    state.context_summary = ContextBuilderAgent().run(repo)
    state.findings = BugReviewAgent().run(repo)
    state.patches = PatchAgent().run(state.findings)

    test_agent = TestAgent()
    state.tests = test_agent.suggest_tests(repo)
    if run_tests:
        state.command_results.append(test_agent.run_existing_tests(repo))

    state.deploy_checks = DeployCheckAgent().run(repo)
    state.token_usage_notes = {
        "estimated_repo_context_tokens": f"{repo.estimated_tokens:,}",
        "multi_agent_steps": "repo_scan -> context_build -> bug_review -> patch_generation -> test_generation -> deploy_check -> report",
        "expected_full_llm_review_tokens": "A medium repository may require 300k-1.5M tokens per complete multi-round review.",
        "scaling_plan": "GitHub webhook and CI integration can trigger review for every commit or pull request.",
    }

    return ReportAgent().run(state, output_path)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="AutoDevOps Copilot repository reviewer")
    parser.add_argument("--repo", required=True, help="Path to the Python repository to review")
    parser.add_argument("--output", default="review_report.md", help="Markdown report output path")
    parser.add_argument("--run-tests", action="store_true", help="Run existing pytest suite")
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    report = run_review(args.repo, args.output, args.run_tests)
    print(f"Review report written to: {report}")
