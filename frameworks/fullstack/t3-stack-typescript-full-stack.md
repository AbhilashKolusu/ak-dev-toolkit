# T3 Stack

> Practical guidance for a TypeScript-first full-stack application combining web UI, API contracts, database access, and validation. Verify current official documentation before use.

**Category:** [Fullstack index](README.md)

**Stack**: Next.js + tRPC + Prisma + Tailwind CSS + NextAuth

```bash
npm create t3-app@latest my-app

# Choose:
# ✅ TypeScript
# ✅ Tailwind CSS
# ✅ tRPC
# ✅ Prisma
# ✅ NextAuth.js (Auth.js)

cd my-app && npm run dev
```

**Project structure**:
```
my-app/
├── src/
│   ├── app/                   # Next.js App Router
│   │   ├── layout.tsx
│   │   ├── page.tsx
│   │   └── api/trpc/[trpc]/route.ts
│   ├── server/
│   │   ├── api/
│   │   │   ├── routers/
│   │   │   │   └── user.ts    # tRPC router
│   │   │   ├── root.ts        # Root router
│   │   │   └── trpc.ts        # tRPC config
│   │   ├── auth.ts            # Auth.js config
│   │   └── db.ts              # Prisma client
│   ├── trpc/
│   │   ├── react.tsx          # Client-side hooks
│   │   └── server.ts          # Server-side caller
│   └── styles/
│       └── globals.css
├── prisma/
│   └── schema.prisma
└── .env
```

**tRPC router**:
```typescript
// src/server/api/routers/user.ts
import { z } from "zod"
import { createTRPCRouter, protectedProcedure, publicProcedure } from "@/server/api/trpc"

export const userRouter = createTRPCRouter({
  // Public query
  getAll: publicProcedure.query(async ({ ctx }) => {
    return ctx.db.user.findMany()
  }),

  // Protected mutation
  create: protectedProcedure
    .input(z.object({ name: z.string().min(1), email: z.string().email() }))
    .mutation(async ({ ctx, input }) => {
      return ctx.db.user.create({ data: input })
    }),

  // By ID
  getById: publicProcedure
    .input(z.object({ id: z.string() }))
    .query(async ({ ctx, input }) => {
      return ctx.db.user.findUnique({ where: { id: input.id } })
    }),
})
```

**Client usage**:
```typescript
// In a React component
import { api } from "@/trpc/react"

function UserList() {
  const { data: users, isLoading } = api.user.getAll.useQuery()
  const createUser = api.user.create.useMutation({
    onSuccess: () => utils.user.getAll.invalidate()
  })

  return (
    <div>
      {users?.map(u => <div key={u.id}>{u.name}</div>)}
      <button onClick={() => createUser.mutate({ name: "Alice", email: "a@b.com" })}>
        Add User
      </button>
    </div>
  )
}
```

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Browser["Browser client"]
    Topic["T3 Stack"]
    Server["Server and API"]
    Data["Database or cache"]
    Ops["Telemetry"]
    Browser -->|"uses"| Topic
    Topic -->|"routes to"| Server
    Server -->|"reads or writes"| Data
    Server -->|"emits"| Ops
```
