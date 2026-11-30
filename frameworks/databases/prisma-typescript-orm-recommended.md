# Prisma (TypeScript ORM) — Recommended

> Setup notes, examples, and practical guidance for Prisma (TypeScript ORM) — Recommended. Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Databases index](README.md)

**Best for**: Type-safe database access in TypeScript/Next.js.

```bash
npm install prisma @prisma/client
npx prisma init --datasource-provider postgresql
```

**`prisma/schema.prisma`**:
```prisma
generator client {
  provider = "prisma-client-js"
}

datasource db {
  provider = "postgresql"
  url      = env("DATABASE_URL")
}

model User {
  id        String   @id @default(cuid())
  email     String   @unique
  name      String?
  role      Role     @default(USER)
  posts     Post[]
  createdAt DateTime @default(now())
  updatedAt DateTime @updatedAt
}

model Post {
  id        String   @id @default(cuid())
  title     String
  content   String?
  published Boolean  @default(false)
  author    User     @relation(fields: [authorId], references: [id])
  authorId  String
  createdAt DateTime @default(now())
}

enum Role {
  USER
  ADMIN
}
```

**Commands**:
```bash
npx prisma migrate dev --name init       # create migration + apply
npx prisma migrate deploy                # apply in production
npx prisma db push                       # push schema without migration
npx prisma generate                      # regenerate client
npx prisma studio                        # GUI at http://localhost:5555
npx prisma db seed                       # run seed script
```

**Usage**:
```typescript
import { PrismaClient } from '@prisma/client'

const prisma = new PrismaClient()

// Find many with filters
const users = await prisma.user.findMany({
  where: {
    role: 'ADMIN',
    createdAt: { gte: new Date('2026-01-01') }
  },
  include: { posts: { where: { published: true } } },
  orderBy: { createdAt: 'desc' },
  take: 10,
  skip: 0
})

// Create
const user = await prisma.user.create({
  data: {
    email: 'alice@example.com',
    name: 'Alice',
    posts: {
      create: { title: 'First Post', published: true }
    }
  }
})

// Upsert
const upserted = await prisma.user.upsert({
  where: { email: 'alice@example.com' },
  update: { name: 'Alice Smith' },
  create: { email: 'alice@example.com', name: 'Alice Smith' }
})

// Transaction
const [post, user] = await prisma.$transaction([
  prisma.post.update({ where: { id: '1' }, data: { published: true } }),
  prisma.user.update({ where: { id: '1' }, data: { name: 'Bob' } })
])

// Raw SQL
const result = await prisma.$queryRaw`
  SELECT * FROM users WHERE email ILIKE ${`%${search}%`}
`
```

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    App["Application"]
    Client["Driver or ORM"]
    Topic["Prisma TypeScript ORM - Recommended"]
    Data["Persistent data"]
    Ops["Backup and monitoring"]
    App -->|"uses"| Client
    Client -->|"connects to"| Topic
    Topic -->|"stores"| Data
    Data -->|"requires"| Ops
```
