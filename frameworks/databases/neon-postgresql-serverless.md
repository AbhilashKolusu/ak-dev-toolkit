# Neon (PostgreSQL serverless)

> Setup notes, examples, and practical guidance for Neon (PostgreSQL serverless). Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Databases index](README.md)

```bash
# .env
DATABASE_URL=postgresql://user:pass@ep-xxx.us-east-1.aws.neon.tech/mydb?sslmode=require

# With connection pooling
DATABASE_URL=postgresql://user:pass@ep-xxx-pooler.us-east-1.aws.neon.tech/mydb

npm install @neondatabase/serverless
```

```typescript
import { neon } from '@neondatabase/serverless'

const sql = neon(process.env.DATABASE_URL!)
const result = await sql`SELECT * FROM users WHERE id = ${userId}`
```

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    App["Application"]
    Client["Driver or ORM"]
    Topic["Neon PostgreSQL serverless"]
    Data["Persistent data"]
    Ops["Backup and monitoring"]
    App -->|"uses"| Client
    Client -->|"connects to"| Topic
    Topic -->|"stores"| Data
    Data -->|"requires"| Ops
```
