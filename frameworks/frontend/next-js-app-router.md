# Next.js (App Router)

> Setup notes, examples, and practical guidance for Next.js (App Router). Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Frontend index](README.md)

**Best for**: Full-stack React apps, SSR, ISR, API routes, App Router.

```bash
# Create new project
npx create-next-app@latest my-app --typescript --tailwind --app --eslint

cd my-app
npm run dev    # http://localhost:3000
```

**Project structure (App Router)**:
```
app/
├── layout.tsx          # Root layout
├── page.tsx            # Home route
├── (auth)/             # Route group
│   ├── login/page.tsx
│   └── signup/page.tsx
├── dashboard/
│   ├── layout.tsx
│   └── page.tsx
├── api/
│   └── route.ts        # API route
components/
lib/
public/
next.config.ts
```

**Key concepts in this Next.js 15 reference**:
- React 19 support
- Turbopack stable (10x faster builds)
- Partial Prerendering (PPR)
- Server Components by default
- Server Actions
- `use cache` directive

**next.config.ts**:
```typescript
import type { NextConfig } from 'next'

const config: NextConfig = {
  experimental: {
    ppr: true,          // Partial Prerendering
    reactCompiler: true
  },
  images: {
    remotePatterns: [{ hostname: 'example.com' }]
  }
}

export default config
```

**Common patterns**:
```typescript
// Server Component (default)
export default async function Page() {
  const data = await fetch('https://api.example.com/data', {
    next: { revalidate: 3600 }  // ISR: revalidate every hour
  })
  const json = await data.json()
  return <div>{json.title}</div>
}

// Server Action
async function createUser(formData: FormData) {
  'use server'
  const name = formData.get('name')
  await db.user.create({ data: { name } })
}

// Dynamic route
// app/blog/[slug]/page.tsx
export default function BlogPost({ params }: { params: { slug: string } }) {
  return <h1>{params.slug}</h1>
}
```

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    User["User"]
    Browser["Browser runtime"]
    Topic["Next.js App Router"]
    Api["Application API"]
    State["Data and UI state"]
    User -->|"uses"| Browser
    Browser -->|"renders"| Topic
    Topic -->|"calls"| Api
    Api -->|"updates"| State
```
