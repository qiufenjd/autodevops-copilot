# Architecture

AutoDevOps Copilot uses a pipeline-style multi-agent architecture.

```text
Repository
  -> Repo Scanner Agent
  -> Context Builder Agent
  -> Bug Review Agent
  -> Patch Agent
  -> Test Agent
  -> Deploy Check Agent
  -> Report Agent
  -> Markdown / future PR comment
```

## Token-heavy design points

- Repository-wide scan builds long context.
- Context Builder compresses files but keeps cross-file relationships.
- Review Agent evaluates multiple engineering dimensions.
- Patch Agent generates change suggestions.
- Test Agent creates regression tests.
- Report Agent writes a complete review artifact.

This provides a credible reason for high token requirements without inventing fake traffic.
