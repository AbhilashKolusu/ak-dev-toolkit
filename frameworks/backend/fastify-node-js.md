# Fastify (Node.js)

> Setup notes, examples, and practical guidance for Fastify (Node.js). Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Backend index](README.md)

**Best for**: Fastest Node.js HTTP server, plugin architecture, schema validation.

```bash
npm install fastify @fastify/cors @fastify/jwt zod
```

```typescript
import Fastify from 'fastify'
import cors from '@fastify/cors'

const app = Fastify({ logger: true })

await app.register(cors, { origin: true })

app.get('/health', async () => ({ status: 'ok' }))

app.post<{ Body: { name: string } }>('/users', {
  schema: {
    body: {
      type: 'object',
      required: ['name'],
      properties: { name: { type: 'string' } }
    }
  }
}, async (request, reply) => {
  return reply.status(201).send({ name: request.body.name })
})

await app.listen({ port: 8000, host: '0.0.0.0' })
```

---
