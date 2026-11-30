# Hono (TypeScript/Edge)

> Setup notes, examples, and practical guidance for Hono (TypeScript/Edge). Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Backend index](README.md)

**Best for**: Ultra-fast APIs, edge runtimes (Cloudflare Workers, Bun, Deno), lightweight.

```bash
npm create hono@latest my-app
# or
bun create hono my-app
```

**`src/index.ts`**:
```typescript
import { Hono } from 'hono'
import { cors } from 'hono/cors'
import { logger } from 'hono/logger'
import { jwt } from 'hono/jwt'
import { zValidator } from '@hono/zod-validator'
import { z } from 'zod'

const app = new Hono()

app.use('*', cors())
app.use('*', logger())

const userSchema = z.object({
  name: z.string().min(1),
  email: z.string().email()
})

app.get('/users', async (c) => {
  return c.json({ users: [] })
})

app.post('/users', zValidator('json', userSchema), async (c) => {
  const body = c.req.valid('json')
  return c.json({ created: body }, 201)
})

export default app
```

**Deploy to Cloudflare Workers**:
```bash
wrangler deploy
```

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Client["Client or event"]
    Topic["Hono TypeScript/Edge"]
    Service["Application services"]
    Data["Database or queue"]
    Ops["Logs and metrics"]
    Client -->|"calls"| Topic
    Topic -->|"routes to"| Service
    Service -->|"reads or writes"| Data
    Service -->|"emits"| Ops
```
