# Astro

> Setup notes, examples, and practical guidance for Astro. Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Frontend index](README.md)

**Best for**: Content-heavy sites, blogs, marketing, islands architecture.

```bash
npm create astro@latest my-site
cd my-site && npm run dev
```

**Islands architecture**:
```astro
---
// .astro file — server by default, zero JS shipped
import ReactCounter from '../components/Counter.tsx'
import VueWidget from '../components/Widget.vue'
---

<html>
  <body>
    <h1>Static Content</h1>
    <!-- Only this component ships JS -->
    <ReactCounter client:load />
    <!-- Loads JS when visible in viewport -->
    <VueWidget client:visible />
  </body>
</html>
```

**Content Collections** (type-safe):
```typescript
// src/content/config.ts
import { defineCollection, z } from 'astro:content'

const blog = defineCollection({
  schema: z.object({
    title: z.string(),
    date: z.date(),
    tags: z.array(z.string())
  })
})

export const collections = { blog }
```

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    User["User"]
    Browser["Browser runtime"]
    Topic["Astro"]
    Api["Application API"]
    State["Data and UI state"]
    User -->|"uses"| Browser
    Browser -->|"renders"| Topic
    Topic -->|"calls"| Api
    Api -->|"updates"| State
```
