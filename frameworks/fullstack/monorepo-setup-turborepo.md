# Monorepo Setup (Turborepo)

> Setup notes, examples, and practical guidance for Monorepo Setup (Turborepo). Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Fullstack index](README.md)

```bash
npx create-turbo@latest my-monorepo

# Structure:
# apps/web/       — Next.js frontend
# apps/api/       — FastAPI or Express backend
# apps/mobile/    — React Native / Expo
# packages/ui/    — Shared UI components
# packages/types/ — Shared TypeScript types
# packages/db/    — Prisma schema + client
```

**turbo.json**:
```json
{
  "$schema": "https://turbo.build/schema.json",
  "pipeline": {
    "build": {
      "dependsOn": ["^build"],
      "outputs": [".next/**", "dist/**"]
    },
    "dev": {
      "cache": false,
      "persistent": true
    },
    "lint": {},
    "test": {
      "dependsOn": ["build"]
    }
  }
}
```

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Browser["Browser client"]
    Topic["Monorepo Setup Turborepo"]
    Server["Server and API"]
    Data["Database or cache"]
    Ops["Telemetry"]
    Browser -->|"uses"| Topic
    Topic -->|"routes to"| Server
    Server -->|"reads or writes"| Data
    Server -->|"emits"| Ops
```
