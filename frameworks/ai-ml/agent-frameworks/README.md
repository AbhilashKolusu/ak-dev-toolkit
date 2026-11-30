# AI Agent Frameworks — Individual Guides

This folder keeps **one guide per framework**. Use this page only to compare options and navigate; framework-specific details live in their own files.

Install an agent framework inside the application project's language package manager and lockfile. Do not treat an OS package or a model-provider API key as an application dependency. See [Package Management and Toolchains](../../../docs/package-management-and-toolchains.md).

| Guide | Primary fit | Language |
|---|---|---|
| [Crew-ai.md](crew-ai.md) | Role-based agent teams and controlled Flows | Python |
| [LangGraph.md](langgraph.md) | Stateful, explicit agent workflows | Python, JavaScript/TypeScript |
| [Microsoft-Agent-Framework.md](microsoft-agent-framework.md) | Microsoft agent apps and workflows | .NET, Python; Go preview |
| [AutoGen.md](autogen.md) | Existing-project reference and migration | Python, .NET |
| [OpenAI-Agents-SDK.md](openai-agents-sdk.md) | Lightweight agents, tools, handoffs, guardrails | Python |
| [Google-ADK.md](google-adk.md) | Agent development across multiple languages | Python, TypeScript, Go, Java, Kotlin |
| [Pydantic-AI.md](pydantic-ai.md) | Typed, testable Python agents | Python |
| [LlamaIndex.md](llamaindex.md) | Retrieval and data-connected applications | Python, TypeScript |
| [Haystack.md](haystack.md) | Composable search/RAG pipelines and agents | Python |
| [Mastra.md](mastra.md) | TypeScript agents and workflows | TypeScript |
| [smolagents.md](smolagents.md) | Minimal, model-agnostic agents and code-agent experiments | Python |
| [Semantic-Kernel.md](semantic-kernel.md) | Model integration and plugins in existing applications | .NET, Python, Java |
| [Agno.md](agno.md) | Agent framework and platform capabilities | Python |
| [DSPy.md](dspy.md) | Programming and optimizing LM pipelines | Python |
| [Claude-Agent-SDK.md](claude-agent-sdk.md) | Embed Claude Code's agent loop in an application | Python, TypeScript |

## Choosing a starting point

```mermaid
flowchart TD
    Need{What do you need most?}
    Need -->|Role-based teams + process control| CrewAI[CrewAI]
    Need -->|Explicit stateful orchestration| Graph[LangGraph]
    Need -->|Microsoft application stack| MAF[Microsoft Agent Framework]
    Need -->|Typed Python agent| Pydantic[Pydantic AI]
    Need -->|Retrieval / knowledge pipelines| Data[LlamaIndex or Haystack]
    Need -->|TypeScript application| Mastra[Mastra]
    Need -->|Existing AutoGen code| Migration[Read AutoGen migration guide]
    CrewAI --> Eval[Prototype, evaluate, secure, observe]
    Graph --> Eval
    MAF --> Eval
    Pydantic --> Eval
    Data --> Eval
    Mastra --> Eval
    Migration --> Eval
```

Treat this as a shortlist, not a ranking. Confirm support, API stability, model/provider compatibility, license, privacy, and deployment requirements in the linked official docs. Keep versions pinned in the project that uses the framework.

GitHub's 2026 Octoverse reports growth in agent-assisted development, but not a ranking of these frameworks. Prioritize task-specific evaluations, permissions, human review, and operational maturity; see [Technology Trends](../../../docs/technology-trends-2026.md).
