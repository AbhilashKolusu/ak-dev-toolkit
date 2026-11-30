# Ollama — Recommended for Local

> Examples may be version-sensitive. Verify current official documentation, compatibility, license, and security guidance before adoption.

**Category:** [AI tools index](README.md)

**Best for**: Running open-source LLMs locally with simple CLI.

```bash
## Install
brew install ollama        # macOS
curl -fsSL https://ollama.com/install.sh | sh  # Linux

## Start server (auto-starts on macOS)
ollama serve

## Pull and run models
ollama pull llama3.3:70b
ollama pull qwen2.5-coder:7b
ollama pull phi4:14b
ollama pull mistral-nemo:12b
ollama pull deepseek-r1:14b
ollama pull nomic-embed-text      # for RAG embeddings

## Run model
ollama run llama3.3:70b

## List local models
ollama list

## API (OpenAI-compatible)
curl http://localhost:11434/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "llama3.3:70b",
    "messages": [{"role": "user", "content": "Hello"}]
  }'
```

**Top models to run locally (April 2026)**:

| Model | Size | Best For |
|---|---|---|
| `llama3.3:70b` | 40GB | General purpose, best open model |
| `qwen2.5-coder:7b` | 4.7GB | Code completion, fast |
| `qwen2.5-coder:32b` | 19GB | Code, high quality |
| `deepseek-r1:14b` | 9GB | Reasoning tasks |
| `mistral-nemo:12b` | 7GB | Fast general purpose |
| `phi4:14b` | 9GB | Microsoft, efficient |
| `gemma3:27b` | 17GB | Google, multimodal |
| `nomic-embed-text` | 274MB | Embeddings for RAG |

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    App["Application or team"]
    Client["Project client"]
    Topic["Ollama - Recommended for Local"]
    Service["Tool or service"]
    Review["Security and operations"]
    App -->|"integrates"| Client
    Client -->|"uses"| Topic
    Topic -->|"connects to"| Service
    Service -->|"requires"| Review
```
