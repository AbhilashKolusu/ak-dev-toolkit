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
