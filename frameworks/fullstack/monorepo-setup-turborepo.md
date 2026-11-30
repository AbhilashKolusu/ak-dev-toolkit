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
