# Turso (SQLite at the edge)

> Setup notes, examples, and practical guidance for Turso (SQLite at the edge). Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Databases index](README.md)

```bash
npm install @libsql/client
```

```typescript
import { createClient } from '@libsql/client'

const db = createClient({
  url: process.env.TURSO_DATABASE_URL!,
  authToken: process.env.TURSO_AUTH_TOKEN!
})

const result = await db.execute('SELECT * FROM users WHERE id = ?', [userId])
```

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    App["Application"]
    Client["Driver or ORM"]
    Topic["Turso SQLite at the edge"]
    Data["Persistent data"]
    Ops["Backup and monitoring"]
    App -->|"uses"| Client
    Client -->|"connects to"| Topic
    Topic -->|"stores"| Data
    Data -->|"requires"| Ops
```
