# AutoDevOps Copilot

AutoDevOps Copilot is a multi-agent engineering assistant for Python web projects. It scans a repository, builds code context, reviews risks, generates fix suggestions, creates pytest test ideas, runs available checks, and writes a structured deployment-readiness report.

This repository is designed as a real, uploadable GitHub project for demonstrating an Agent / AI-driven engineering workflow.

## What problem does it solve?

Small and medium-sized backend projects often lack enough time for continuous code review, regression testing, and deployment verification. Bugs around authentication, validation, scheduled jobs, timezone handling, configuration, and database operations are easy to miss.

AutoDevOps Copilot automates the first round of engineering review:

- Understands a Python repository structure
- Detects FastAPI / Flask / Django-style backend patterns
- Reviews auth, configuration, API validation, error handling, logging, timezones, scheduled tasks, and tests
- Generates actionable bug findings
- Suggests minimal patches
- Generates pytest-oriented test plans
- Runs safe local commands such as pytest when available
- Produces Markdown reports for GitHub PRs or team review

## Agent workflow

1. **Repo Scanner Agent**
   - Reads source files, dependency files, environment examples, tests, routes, models, services, and scripts.

2. **Context Builder Agent**
   - Builds compact context packs from relevant files and keeps token usage explainable.

3. **Bug Review Agent**
   - Reviews authentication, parameter validation, exception handling, concurrency, timezone logic, database transactions, secrets, and deployment risks.

4. **Patch Agent**
   - Generates minimal patch suggestions and explains the reason for each change.

5. **Test Agent**
   - Generates pytest cases and optionally runs existing tests.

6. **Deploy Check Agent**
   - Checks environment variables, startup command, migration risks, log paths, timezones, and production readiness.

7. **Report Agent**
   - Writes a Markdown report with findings, suggested fixes, test plan, and deployment checklist.

## Why this project needs high token usage

A complete run may need to read many files, summarize cross-file relationships, review multiple risks, generate patches, create tests, and analyze test output. Medium-sized repositories can require hundreds of thousands of tokens per full review, especially when multiple agents perform several iterations.

The project is intentionally structured to show legitimate high-token usage:

- Full repository scanning
- Long-context code understanding
- Multi-agent review chain
- Patch generation
- Test generation and validation
- Report generation
- Future GitHub Webhook / CI integration

## Quick start

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python main.py --repo . --output examples/sample_report.md
```

Run the web dashboard:

```bash
uvicorn web.app:app --host 0.0.0.0 --port 8000 --reload
```

Open:

```text
http://127.0.0.1:8000
```

## Optional OpenAI integration

The project can run in local heuristic mode without an API key. To enable LLM-backed review, set:

```bash
OPENAI_API_KEY=your_key_here
OPENAI_MODEL=gpt-5.1
USE_LLM=true
```

The local heuristic mode is included so reviewers can run the demo without external services.

## CLI usage

```bash
python main.py --repo /path/to/python/project --output report.md
```

Optional:

```bash
python main.py --repo /path/to/python/project --output report.md --run-tests
```

## Repository structure

```text
autodevops-copilot/
├── agents/
├── services/
├── templates/
├── examples/
├── docs/
├── tests/
├── web/
├── main.py
├── config.py
├── requirements.txt
└── README.md
```

## Roadmap

- GitHub Webhook integration
- Pull Request comment bot
- HTML report export
- Historical report comparison
- Multi-repository team workspace
- Dockerized worker queue
- CI/CD deployment gate
