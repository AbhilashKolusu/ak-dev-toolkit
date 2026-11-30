# Drizzle ORM

> Setup notes, examples, and practical guidance for Drizzle ORM. Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Databases index](README.md)

**Best for**: Lightweight TypeScript ORM, SQL-like API, excellent for edge runtimes.

```bash
npm install drizzle-orm pg
npm install -D drizzle-kit @types/pg
```

**`src/db/schema.ts`**:
```typescript
import { pgTable, serial, text, boolean, timestamp, varchar } from 'drizzle-orm/pg-core'
import { relations } from 'drizzle-orm'

export const users = pgTable('users', {
  id: serial('id').primaryKey(),
  email: varchar('email', { length: 255 }).notNull().unique(),
  name: text('name'),
  createdAt: timestamp('created_at').defaultNow()
})

export const posts = pgTable('posts', {
  id: serial('id').primaryKey(),
  title: text('title').notNull(),
  published: boolean('published').default(false),
  authorId: serial('author_id').references(() => users.id)
})

export const usersRelations = relations(users, ({ many }) => ({
  posts: many(posts)
}))
```

**`drizzle.config.ts`**:
```typescript
import { defineConfig } from 'drizzle-kit'

export default defineConfig({
  schema: './src/db/schema.ts',
  out: './drizzle',
  dialect: 'postgresql',
  dbCredentials: { url: process.env.DATABASE_URL! }
})
```

**Usage**:
```typescript
import { drizzle } from 'drizzle-orm/node-postgres'
import { Pool } from 'pg'
import { eq, and, like, desc } from 'drizzle-orm'
import { users, posts } from './schema'

const pool = new Pool({ connectionString: process.env.DATABASE_URL })
const db = drizzle(pool, { schema: { users, posts } })

// Select
const allUsers = await db.select().from(users).orderBy(desc(users.createdAt))

// With filter
const admins = await db.select().from(users).where(eq(users.role, 'admin'))

// Join
const usersWithPosts = await db
  .select()
  .from(users)
  .leftJoin(posts, eq(posts.authorId, users.id))
  .where(eq(posts.published, true))

// Insert
const [newUser] = await db.insert(users).values({ email: 'a@b.com', name: 'Alice' }).returning()

// Update
await db.update(users).set({ name: 'Bob' }).where(eq(users.id, 1))

// Delete
await db.delete(users).where(eq(users.id, 1))
```

```bash
npx drizzle-kit generate    # generate migration
npx drizzle-kit migrate     # run migrations
npx drizzle-kit studio      # GUI
```

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    App["Application"]
    Client["Driver or ORM"]
    Topic["Drizzle ORM"]
    Data["Persistent data"]
    Ops["Backup and monitoring"]
    App -->|"uses"| Client
    Client -->|"connects to"| Topic
    Topic -->|"stores"| Data
    Data -->|"requires"| Ops
```
