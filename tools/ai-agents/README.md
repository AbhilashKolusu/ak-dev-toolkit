# AI Agents for Developer and Operations Workflows

This folder contains prototype code examples for connecting an LLM to repository or operations workflows. They are learning material, not a production-ready agent service.

## Common use cases

- Summarize pull requests or incidents to help a human reviewer.
- Draft runbook steps or change summaries from approved context.
- Compare model output quality, latency, and cost using a fixed evaluation set.

Use read-only access by default. Require human approval for code changes, infrastructure changes, incident actions, releases, and any operation that can affect users or production systems.

## Files actually present

| File | Purpose |
|---|---|
| [agents/devops_crew.py](agents/devops_crew.py) | CrewAI-based workflow example. |
| [scripts/incident_responder.py](scripts/incident_responder.py) | Incident-response example. Review its actions and integrations before execution. |
| [scripts/llm_code_reviewer.py](scripts/llm_code_reviewer.py) | Pull-request review example. |
| [configs/agent_config.yaml](configs/agent_config.yaml) | Example agent configuration; do not put credentials in this file. |

There is no checked-in package manifest or lockfile for this folder. Before running or extending an example, inspect its imports, create an isolated Python environment, and record pinned dependencies in a project manifest. See [Python setup](../../setup/python/README.md) and [Package Management and Toolchains](../../docs/package-management-and-toolchains.md).

## Architecture

```mermaid
flowchart LR
    Trigger[Approved event] --> Context[Minimum required context]
    Context --> Agent[Model + bounded workflow]
    Agent --> Draft[Proposed result]
    Draft --> Review[Human review and tests]
    Review -->|Approved| Action[Explicitly authorized action]
    Review -->|Rejected| Stop[Stop and record outcome]
    Agent --> Trace[Evaluation · privacy · cost logs]
```

## Platform and package considerations

- Hosted model APIs need a supported network connection and a secret manager; local inference depends on the operating system, available memory, and accelerator support.
- Keep provider SDKs, agent frameworks, and tool integrations as project-local dependencies. Pin versions and check framework/provider compatibility.
- Do not pass broad repository, cloud, or shell permissions to an agent by default.
- Do not place API keys or personal access tokens in source, YAML, logs, or prompts. Use approved environment/secret injection.
- Treat model output as untrusted input. Validate generated changes and test the actual workflow before enabling integrations.

GitHub's 2026 Octoverse reports growth in agent-assisted pull requests. That trend makes review, least privilege, evaluation, and traceability more important—not optional.

For framework comparisons, see [AI Agent Frameworks](../../frameworks/ai-ml/agent-frameworks/README.md), [AI Tools](../ai/README.md), and [LLM-Ops](../llm-ops/README.md).

## Sources

- [GitHub Octoverse 2026](https://github.blog/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/)
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)
