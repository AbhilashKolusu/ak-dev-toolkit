# Open WebUI

> Examples may be version-sensitive. Verify current official documentation, compatibility, license, and security guidance before adoption.

**Category:** [AI tools index](README.md)

**Best for**: Web UI for Ollama and OpenAI, multi-user, RAG built-in.

```bash
## Docker (connects to Ollama on host)
docker run -d \
  -p 3000:8080 \
  -v open-webui:/app/backend/data \
  --add-host=host.docker.internal:host-gateway \
  -e OLLAMA_BASE_URL=http://host.docker.internal:11434 \
  ghcr.io/open-webui/open-webui:main

## With bundled Ollama (GPU)
docker run -d \
  -p 3000:8080 \
  --gpus all \
  -v ollama:/root/.ollama \
  -v open-webui:/app/backend/data \
  ghcr.io/open-webui/open-webui:ollama
```

Access at `http://localhost:3000`

---
