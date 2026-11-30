# Frameworks and Stack Selection

Curated setup guides for common application stacks. Framework names are intentionally version-neutral: check each project's release and support docs before starting or upgrading a project.

**Reviewed:** November 2026

## Choose by problem

| Category | Start with | Compare / consider |
|---|---|---|
| [Frontend](frontend/README.md) | React + TypeScript, Vue, Svelte | Angular for an opinionated enterprise platform; Astro for content sites |
| [Backend](backend/README.md) | FastAPI, Django, NestJS | Hono for small edge APIs; Go or Rust when operational/performance constraints justify them |
| [Mobile](mobile/README.md) | React Native + Expo or Flutter | Native SwiftUI / Jetpack Compose when platform-specific UX is central |
| [Full-stack](fullstack/README.md) | Next.js, SvelteKit, Nuxt | Keep a separate API when independent clients or team boundaries need it |
| [AI/ML](ai-ml/README.md) | Python + PyTorch / Hugging Face | See the [individual agent framework guides](ai-ml/agent-frameworks/README.md) |
| [CSS/UI](css-ui/README.md) | CSS variables + Tailwind or a component system | Prefer accessible primitives and a maintained design system |
| [Testing](testing/README.md) | Unit + integration + browser tests | Playwright for browser journeys; pytest for Python |
| [Databases](databases/README.md) | PostgreSQL, SQLite for embedded use | Add a vector store or cache only for a defined workload |
| [Desktop apps](desktop/README.md) | Tauri or Electron | Compare web-runtime footprint, native integration, and update model |
| [Data engineering](data-engineering/README.md) | dbt, Dagster, Prefect | Separate transformations from orchestration where useful |
| [Workflow orchestration](workflow-orchestration/README.md) | Temporal | Use durable workflows for long-running, retryable business processes |
| [Identity and authentication](identity/README.md) | Auth.js, Better Auth, Keycloak | Choose based on application model, identity provider, and compliance needs |
| [Event streaming](event-streaming/README.md) | Kafka or NATS | Match delivery guarantees and operating complexity to the workload |
| [Game development](game-development/README.md) | Godot, Unity, Unreal Engine | Choose by target platform, team skills, and licensing constraints |
| [Vector search](databases/README.md) | pgvector, Qdrant, Weaviate | Select by data ownership, scale, filtering, and operational needs |

## Newer tools worth evaluating

These are options to investigate, not automatic replacements for established stacks:

| Tool / approach | Where it fits | Maturity check |
|---|---|---|
| Bun and Deno | JavaScript/TypeScript runtime plus integrated developer tooling | Validate Node compatibility and hosting support |
| Hono | Small HTTP services across Node, edge, and alternative runtimes | Check adapters and platform constraints |
| TanStack Start | Full-stack React apps with TanStack Router | Review current release status and ecosystem before production use |
| React Router framework mode | Full-stack React routing and server rendering | Use the current starter docs rather than legacy Remix setup commands |
| Polars and DuckDB | Local/data engineering and analytical workloads | Benchmark with representative data |
| MCP | Standardized connections between AI applications and tools | Apply least privilege and trust boundaries to every server |

## Stack selection at a glance

```mermaid
flowchart LR
    Need{What are you building?}
    Need -->|Content-first website| Astro[Astro]
    Need -->|Interactive web app| UI[React · Vue · Svelte · Angular]
    Need -->|Full-stack web app| Full[Next.js · SvelteKit · Nuxt]
    Need -->|Mobile app| Mobile[React Native + Expo · Flutter · Native]
    Need -->|API or service| API[FastAPI · Django · NestJS · Go]
    Need -->|AI / data product| AI[Python + model / data tools]
    UI --> Type[TypeScript where it fits]
    Full --> Type
    Mobile --> Type
    API --> Test[Unit + integration + contract tests]
    Type --> Test
    AI --> Test
    Test --> Ship[Build · observe · secure · deploy]
```

## Practical guidance

- Choose the smallest stack that meets product and team needs.
- Prefer TypeScript for JavaScript projects with multiple contributors or substantial code; JavaScript remains a good fit for small scripts and simple projects.
- Prefer Python for AI, data, and automation ecosystems. `uv` is a modern option for Python environments and dependency management.
- Consider Go or Rust for systems, infrastructure, and performance-sensitive services; account for their distinct learning and build costs.
- Use a framework's supported defaults and official scaffolder instead of assembling plugins from old snippets.
- Treat AI-generated code as untrusted until reviewed, tested, and checked for security and licensing requirements.
- Use the project's own manifest and lockfile. Host package managers install toolchains; they do not replace application dependency management.
- Compare framework maturity, supported platforms, deployment targets, package ecosystem, and team skills before treating a trend as a reason to adopt.

For cross-platform installs and package relationships, see [Package Management and Toolchains](../docs/package-management-and-toolchains.md) and [Development Platforms](../docs/platforms-and-workflows.md).

## Existing guides

- [Frontend](frontend/README.md)
- [Backend](backend/README.md)
- [Mobile](mobile/README.md)
- [AI/ML](ai-ml/README.md)
- [CSS/UI](css-ui/README.md)
- [Full-stack](fullstack/README.md)
- [Testing](testing/README.md)
- [Databases and ORMs](databases/README.md)

## 2026 research notes

The Stack Overflow 2026 survey reports broad use of JavaScript, Python, TypeScript, and PostgreSQL among respondents. GitHub's 2026 Octoverse reports growth in agent-assisted development. Neither source ranks frameworks or proves that a specific stack is best for a project. Use these as learning signals, then validate maintainership, support, platform fit, and package compatibility.

- [GitHub Octoverse 2026](https://github.blog/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/)
- [Stack Overflow Developer Survey 2026](https://survey.stackoverflow.co/2026/technology/)
- [Official TypeScript docs](https://www.typescriptlang.org/docs/)
- [Python releases](https://www.python.org/downloads/)
