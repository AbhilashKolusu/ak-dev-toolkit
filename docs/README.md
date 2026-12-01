# Visual Maps and Diagrams

This page uses Mermaid, which GitHub renders directly in Markdown. The diagrams describe the toolkit and recommended workflows; they are intentionally technology-neutral so they remain useful as versions change.

## Cross-cutting guides

| Guide | What it explains |
|---|---|
| [Guide Authoring and Repository Organization](guide-authoring.md) | How product guides describe fit, compatibility, setup, verification, and lifecycle. |
| [Software Guide Template](software-guide-template.md) | Reusable structure for a product or technology page. |
| [Development Platforms and Workflows](platforms-and-workflows.md) | How host OS, target platform, runtimes, containers, and cloud services fit together. |
| [Package Management and Toolchains](package-management-and-toolchains.md) | OS package managers, runtime managers, language package ecosystems, manifests, and lockfiles. |
| [Technology Trends and How to Read Them](technology-trends-2026.md) | Dated adoption signals with caveats and primary sources. |

## 1. Repository navigation

```mermaid
flowchart TD
    Repo[AK Developer Toolkit]
    Repo --> Learn[Languages + Frameworks]
    Repo --> Prepare[Setup guides]
    Repo --> Build[Tools + Containers]
    Repo --> Operate[Networking + Security]
    Repo --> Examples[Projects]
    Repo --> Docs[Docs + diagrams]
    Learn --> Lang[Language choice]
    Learn --> Framework[Framework and stack choice]
    Prepare --> OS[Operating system]
    Prepare --> Runtime[Language runtimes]
    Build --> Dev[Developer workflow]
    Build --> Delivery[CI/CD + platform operations]
    Build --> AI[AI development + LLM-Ops]
```

## 2. From idea to production

```mermaid
flowchart LR
    A[Understand the requirement] --> B[Choose a supported stack]
    B --> C[Create reproducible environment]
    C --> D[Implement small increments]
    D --> E[Unit + integration + end-to-end tests]
    E --> F[Security and dependency review]
    F --> G[Build and deploy]
    G --> H[Observe health and user outcomes]
    H -->|Feedback| A
```

## 3. Typical web application boundaries

```mermaid
flowchart TB
    User[Browser or mobile client] --> Edge[CDN / gateway / ingress]
    Edge --> Web[Web UI or API]
    Web --> Auth[Identity and authorization]
    Web --> Domain[Domain services]
    Domain --> DB[(Relational / document database)]
    Domain --> Cache[(Cache, when justified)]
    Domain --> Queue[Queue or event stream, when asynchronous work is needed]
    Queue --> Worker[Background worker]
    Web --> Telemetry[Logs + metrics + traces]
    Domain --> Telemetry
    Worker --> Telemetry
```

## 4. Responsible AI application lifecycle

```mermaid
flowchart LR
    Input[User request] --> Policy[Input validation + access policy]
    Policy --> App[Application or agent workflow]
    App --> Model[Model provider or local model]
    App --> Tools[Approved tools / APIs]
    Model --> Review[Output validation and safety checks]
    Tools --> Review
    Review --> Result[User-facing result]
    App --> Trace[Trace, evaluate, monitor cost]
    Model --> Trace
    Tools --> Trace
    Trace --> Eval[Regression evaluation]
    Eval --> App
```

## Editing convention

Keep a concise, topic-specific Mermaid architecture, relationship, or workflow diagram in every Markdown guide, after the introductory overview when practical or in a clearly labeled architecture section. Add a short sentence to explain its scope; mark conceptual flows as non-deployment blueprints. Do not reuse one generic diagram across unrelated guides when the relationships differ.

Run `python3 tools/developer/validate_docs.py` from the repository root to check diagram coverage, local links, and fenced code blocks.
