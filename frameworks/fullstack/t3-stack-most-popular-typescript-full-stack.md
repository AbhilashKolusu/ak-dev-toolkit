# T3 Stack — Most Popular TypeScript Full-Stack

> Setup notes, examples, and practical guidance for T3 Stack — Most Popular TypeScript Full-Stack. Examples may be version-sensitive; verify current official documentation before use.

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
