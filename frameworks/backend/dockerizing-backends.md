# Docker for any backend

> Setup notes, examples, and practical guidance for Docker for any backend. Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Backend index](README.md)

```dockerfile
# FastAPI
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]

# Node.js (NestJS/Express/Hono)
FROM node:22-alpine AS builder
WORKDIR /app
COPY package*.json .
RUN npm ci
COPY . .
RUN npm run build

FROM node:22-alpine
WORKDIR /app
COPY --from=builder /app/dist ./dist
COPY --from=builder /app/node_modules ./node_modules
CMD ["node", "dist/main.js"]
```

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Client["Client or event"]
    Topic["Docker for any backend"]
    Service["Application services"]
    Data["Database or queue"]
    Ops["Logs and metrics"]
    Client -->|"calls"| Topic
    Topic -->|"routes to"| Service
    Service -->|"reads or writes"| Data
    Service -->|"emits"| Ops
```
