# Local AI Setup

> Examples may be version-sensitive. Verify current official documentation, compatibility, license, and security guidance before adoption.

**Category:** [AI tools index](README.md)

## Environment Variables (`.env`)
```bash
## Core AI APIs
ANTHROPIC_API_KEY=sk-ant-...
OPENAI_API_KEY=sk-...
GOOGLE_API_KEY=...
GROQ_API_KEY=...
TOGETHER_API_KEY=...

## Observability
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=...
LANGCHAIN_PROJECT=my-project

## Local inference
OLLAMA_BASE_URL=http://localhost:11434

## Vector DBs
QDRANT_URL=http://localhost:6333
CHROMA_HOST=localhost
CHROMA_PORT=8000
```

## Python virtual environment setup
```bash
python -m venv .venv
source .venv/bin/activate    # macOS/Linux
.venv\Scripts\activate       # Windows

pip install anthropic openai langchain langgraph llama-index crewai pydantic-ai litellm chromadb qdrant-client
```

## Docker Compose — Local AI Stack
```yaml
## docker-compose.ai.yml
version: "3.9"
services:
  ollama:
    image: ollama/ollama
    ports:
      - "11434:11434"
    volumes:
      - ollama:/root/.ollama
    deploy:
      resources:
        reservations:
          devices:
            - driver: nvidia
              count: all
              capabilities: [gpu]

  open-webui:
    image: ghcr.io/open-webui/open-webui:main
    ports:
      - "3000:8080"
    environment:
      - OLLAMA_BASE_URL=http://ollama:11434
    volumes:
      - open-webui:/app/backend/data
    depends_on:
      - ollama

  qdrant:
    image: qdrant/qdrant
    ports:
      - "6333:6333"
    volumes:
      - qdrant:/qdrant/storage

  langfuse:
    image: langfuse/langfuse
    ports:
      - "3001:3000"
    environment:
      - DATABASE_URL=postgresql://postgres:postgres@postgres:5432/langfuse
      - NEXTAUTH_SECRET=secret
      - NEXTAUTH_URL=http://localhost:3001

volumes:
  ollama:
  open-webui:
  qdrant:
  langfuse:
```

```bash
docker compose -f docker-compose.ai.yml up -d

## Pull a model after Ollama starts
docker exec -it <ollama-container-id> ollama pull llama3.3:70b
```

## macOS AI Dev Setup Script
```bash
#!/bin/bash
## Install AI dev essentials

## Ollama
brew install ollama
ollama pull llama3.3:70b
ollama pull qwen2.5-coder:7b
ollama pull nomic-embed-text

## Claude Code
npm install -g @anthropic-ai/claude-code

## Python AI stack
python -m venv ~/ai-venv
source ~/ai-venv/bin/activate
pip install anthropic openai langchain langgraph llama-index \
            crewai pydantic-ai litellm chromadb qdrant-client \
            aider-chat promptfoo

## Node AI tools
npm install -g promptfoo @anthropic-ai/claude-code

echo "AI stack ready!"
```

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    App["Application or team"]
    Client["Project client"]
    Topic["Local AI Setup"]
    Service["Tool or service"]
    Review["Security and operations"]
    App -->|"integrates"| Client
    Client -->|"uses"| Topic
    Topic -->|"connects to"| Service
    Service -->|"requires"| Review
```
