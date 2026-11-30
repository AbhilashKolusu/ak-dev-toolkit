# API Design Best Practices

> Setup notes, examples, and practical guidance for API Design Best Practices. Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Backend index](README.md)

## REST vs GraphQL vs tRPC vs gRPC

| Protocol | Best For | Libraries |
|---|---|---|
| REST | Public APIs, mobile | Express, FastAPI, Hono |
| GraphQL | Flexible queries, BFF | Apollo, Pothos, Strawberry |
| tRPC | TypeScript full-stack | tRPC, Next.js |
| gRPC | Microservices, low-latency | grpc-node, grpcio |

## Authentication patterns

```bash
# JWT with refresh tokens (most common)
npm install jsonwebtoken bcrypt
pip install python-jose[cryptography] passlib

# OAuth2 / Social login
npm install next-auth    # Next.js
pip install authlib      # Python

# API keys
# Store hashed in DB, validate on each request
```

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Client["Client or event"]
    Topic["API Design Best Practices"]
    Service["Application services"]
    Data["Database or queue"]
    Ops["Logs and metrics"]
    Client -->|"calls"| Topic
    Topic -->|"routes to"| Service
    Service -->|"reads or writes"| Data
    Service -->|"emits"| Ops
```
