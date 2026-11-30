# Redis / Upstash

> Setup notes, examples, and practical guidance for Redis / Upstash. Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Databases index](README.md)

```bash
npm install ioredis
# OR serverless:
npm install @upstash/redis
```

```typescript
// Upstash (serverless, edge-compatible)
import { Redis } from '@upstash/redis'

const redis = new Redis({
  url: process.env.UPSTASH_REDIS_REST_URL!,
  token: process.env.UPSTASH_REDIS_REST_TOKEN!
})

// Cache
await redis.set('user:1', JSON.stringify(user), { ex: 3600 })
const cached = await redis.get<User>('user:1')

// Rate limiting
const requests = await redis.incr(`ratelimit:${ip}`)
await redis.expire(`ratelimit:${ip}`, 60)
if (requests > 100) throw new Error('Rate limit exceeded')

// Session store
await redis.hset(`session:${sessionId}`, { userId, expiresAt })
```

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    App["Application"]
    Client["Driver or ORM"]
    Topic["Redis / Upstash"]
    Data["Persistent data"]
    Ops["Backup and monitoring"]
    App -->|"uses"| Client
    Client -->|"connects to"| Topic
    Topic -->|"stores"| Data
    Data -->|"requires"| Ops
```
