# AI Tools — Complete Reference & Setup Guide

A comprehensive guide to AI tools for coding, automation, local inference, and agentic workflows.
Updated: November 2026.

> **Fast-moving field:** Product features, model names, SDKs, pricing, and CLI commands change frequently. Treat model IDs and commands below as examples; verify current vendor docs and release notes before use. Never paste production credentials into prompts, source files, or shared settings.

Keep SDKs and agent libraries as project-local dependencies, and pin them in the project manifest/lockfile. Local inference runtimes, editor extensions, and hosted model APIs are separate installation and privacy decisions. See [Package Management and Toolchains](../../docs/package-management-and-toolchains.md), [Development Platforms](../../docs/platforms-and-workflows.md), and [2026 trend sources](../../docs/technology-trends-2026.md).

## Current landscape

| Need | Examples to evaluate | Check before adopting |
|---|---|---|
| AI coding assistant | GitHub Copilot, Claude Code, Cursor, Windsurf, Gemini CLI, OpenAI Codex CLI, Aider | Repository access, command permissions, data retention, review workflow |
| Python agent framework | CrewAI, LangGraph, Pydantic AI, OpenAI Agents SDK, Google ADK | State, retries, human approval, tracing, provider portability |
| .NET / Java / Go agent framework | Microsoft Agent Framework, Google ADK, Semantic Kernel | Confirm language-specific feature maturity and production support |
| TypeScript agent framework | Mastra, LangGraph.js, Google ADK, provider SDKs | Runtime support, tool contracts, durable execution |
| Retrieval / pipeline framework | LlamaIndex, Haystack | Data connectors, retrieval quality, deterministic pipeline boundaries |
| Tool interoperability | [Model Context Protocol](https://modelcontextprotocol.io/) | Server identity, least privilege, data exposure, transport security |
| Local inference | Ollama, LM Studio, vLLM | Hardware, model license, context size, throughput |
| Evaluation and tracing | Langfuse, LangSmith, MLflow, Promptfoo | Dataset quality, privacy, reproducible evaluation |

```mermaid
flowchart LR
    Developer[Developer + repository] --> Assistant[AI assistant]
    Assistant --> Context[Approved context and tools]
    Context --> Model[Hosted or local model]
    Model --> Assistant
    Assistant --> Diff[Proposed change]
    Diff --> Review[Human review + tests + security checks]
    Review -->|Approved| Merge[Version control]
    Review -->|Revise| Assistant
```

Choose a workflow with clear permission boundaries and human review. See [LLM-Ops](../llm-ops/README.md) for runtime evaluation and observability.

---

## Individual guides

### AI Coding Assistants

- [Claude Code (Anthropic)](claude-code-anthropic.md)
- [Cursor](cursor.md)
- [GitHub Copilot](github-copilot.md)
- [Aider](aider.md)
- [Continue.dev](continue-dev.md)
- [Windsurf (Codeium)](windsurf-codeium.md)
- [Zed Editor](zed-editor.md)

### Local LLM Runners

- [Ollama — Recommended for Local](ollama-recommended-for-local.md)
- [LM Studio](lm-studio.md)
- [Jan](jan.md)
- [Open WebUI](open-webui.md)
- [AnythingLLM](anythingllm.md)

### AI Agent Frameworks

See the [individual agent framework guides](../../frameworks/ai-ml/agent-frameworks/README.md).

### LLM APIs & SDKs

- [Anthropic (Claude)](anthropic-claude.md)
- [OpenAI](openai.md)
- [Google Gemini](google-gemini.md)
- [Groq (Ultra-fast inference)](groq-ultra-fast-inference.md)
- [Together AI](together-ai.md)
- [Replicate](replicate.md)
- [LiteLLM — Universal LLM Gateway](litellm-universal-llm-gateway.md)

### RAG & Knowledge Tools

- [Chroma (Local Vector DB)](chroma-local-vector-db.md)
- [Qdrant](qdrant.md)
- [Weaviate](weaviate.md)
- [pgvector (Postgres)](pgvector-postgres.md)
- [Pinecone (Cloud)](pinecone-cloud.md)

### MCP Server Setup

- [MCP Server Setup](mcp-server-setup.md)

### AI Image & Media Tools

- [ComfyUI (Local Stable Diffusion)](comfyui-local-stable-diffusion.md)
- [Automatic1111 WebUI](automatic1111-webui.md)
- [Replicate API (Cloud image gen)](replicate-api-cloud-image-gen.md)

### Observability & Evaluation

- [LangSmith (LangChain tracing)](langsmith-langchain-tracing.md)
- [Langfuse (Open-source LLM observability)](langfuse-open-source-llm-observability.md)
- [Weights & Biases](weights-and-biases.md)
- [Promptfoo (LLM testing)](promptfoo-llm-testing.md)

### Local AI Setup

- [Local AI Setup](local-ai-setup.md)

### Model Selection Quick Reference

- [Model Selection Quick Reference](model-selection-quick-reference.md)
