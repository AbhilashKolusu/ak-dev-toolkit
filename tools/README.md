# Developer Tools Index

Find tools by the work they support. Prefer actively maintained tools, official installation instructions, and project-local configuration that teammates can reproduce.

**Reviewed:** November 2026

## Tool map

| Area | Guide | Use it for |
|---|---|---|
| Developer productivity | [Developer tools](developer/README.md) | Editors, Git, and daily workflow |
| DevOps | [DevOps](devops/README.md) | CI/CD, containers, infrastructure, operations |
| AI-assisted development | [AI tools](ai/README.md) | Coding assistants, local models, agent frameworks, MCP |
| LLM operations | [LLM-Ops](llm-ops/README.md) | Evaluation, tracing, serving, cost and quality |
| Platform engineering | [Platform engineering](platform-engineering/README.md) | Internal platforms, service templates, golden paths |
| Observability | [Observability](observability/README.md) | Logs, metrics, traces, dashboards |
| DevSecOps | [DevSecOps](devsecops/README.md) | Security checks within delivery pipelines |
| FinOps | [FinOps](finops/README.md) | Cloud cost visibility and optimization |
| GitOps | [GitOps](gitops/README.md) | Declarative delivery and Git-based operations |

## A sensible toolchain

```mermaid
flowchart LR
    Code[Editor + language tools] --> Change[Git branch + review]
    Change --> CI[CI: lint · test · scan]
    CI --> Artifact[Build immutable artifact]
    Artifact --> Deploy[Deploy through approved workflow]
    Deploy --> Observe[Logs · metrics · traces]
    Observe --> Improve[Feedback and follow-up]
    Improve --> Code
```

## Selection checklist

- Does the tool solve a recurring problem, or add another system to maintain?
- Is it compatible with the project's runtime, license, security policy, and deployment target?
- Can teammates reproduce setup from a checked-in manifest or clear README?
- Is there an exit path and a reasonable migration story?
- For AI tools: what data leaves the machine, what actions can the tool take, and how are changes reviewed?

## Keep this index useful

Record the purpose, supported platform, installation source, and official documentation for any new tool. Keep version pins in project manifests rather than in a generic catalog, and review fast-changing products periodically.

For package-manager boundaries and cross-platform installation, see [Package Management and Toolchains](../docs/package-management-and-toolchains.md). For current adoption evidence and how to interpret it, see [Technology Trends](../docs/technology-trends-2026.md).
