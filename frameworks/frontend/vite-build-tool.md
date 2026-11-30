# Vite (Build Tool)

> Setup notes, examples, and practical guidance for Vite (Build Tool). Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Frontend index](README.md)

Used by: React, Vue, Svelte, Solid, Astro

```bash
npm create vite@latest my-app -- --template react-ts

# Templates: vanilla, vanilla-ts, vue, vue-ts, react, react-ts,
#             react-swc-ts, svelte, svelte-ts, solid-ts, qwik-ts
```

**vite.config.ts**:
```typescript
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import path from 'path'

export default defineConfig({
  plugins: [react()],
  resolve: {
    alias: { '@': path.resolve(__dirname, './src') }
  },
  server: {
    port: 3000,
    proxy: {
      '/api': 'http://localhost:8000'
    }
  }
})
```

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    User["User"]
    Browser["Browser runtime"]
    Topic["Vite Build Tool"]
    Api["Application API"]
    State["Data and UI state"]
    User -->|"uses"| Browser
    Browser -->|"renders"| Topic
    Topic -->|"calls"| Api
    Api -->|"updates"| State
```
