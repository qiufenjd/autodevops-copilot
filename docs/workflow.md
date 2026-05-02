# Workflow

1. Developer runs the CLI or opens the dashboard.
2. System scans the repository.
3. Context Builder creates a review pack.
4. Bug Review Agent creates findings.
5. Patch Agent converts findings into suggested fixes.
6. Test Agent creates pytest suggestions and optionally runs tests.
7. Deploy Check Agent reviews release readiness.
8. Report Agent writes Markdown output.

Future versions can connect to GitHub Webhooks so every pull request receives an automated report.
