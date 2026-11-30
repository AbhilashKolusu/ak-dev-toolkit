# Deployment Platforms

> Setup notes, examples, and practical guidance for Deployment Platforms. Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Fullstack index](README.md)

| Platform | Best For | Framework Support |
|---|---|---|
| Vercel | Next.js, SvelteKit, Astro | Excellent |
| Netlify | Any static + serverless | Great |
| Cloudflare Pages | Edge, Hono, Remix | Growing |
| Railway | Any backend container | Great |
| Render | Full-stack apps | Great |
| Fly.io | Docker, global deploy | Good |
| AWS Amplify | Full-stack, AWS ecosystem | Good |
| Supabase | BaaS, Postgres, auth | Great |
| PlanetScale | MySQL serverless | Good (deprecated branches) |
| Neon | Postgres serverless | Excellent |

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Browser["Browser client"]
    Topic["Deployment Platforms"]
    Server["Server and API"]
    Data["Database or cache"]
    Ops["Telemetry"]
    Browser -->|"uses"| Topic
    Topic -->|"routes to"| Server
    Server -->|"reads or writes"| Data
    Server -->|"emits"| Ops
```
