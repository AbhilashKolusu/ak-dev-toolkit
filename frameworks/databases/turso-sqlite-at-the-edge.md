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
