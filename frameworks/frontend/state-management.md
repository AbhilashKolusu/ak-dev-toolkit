# State Management

> Setup notes, examples, and practical guidance for State Management. Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Frontend index](README.md)

| Library | Framework | Pattern |
|---|---|---|
| Zustand | React | Minimal, hooks-based |
| Jotai | React | Atomic state |
| TanStack Query | React/Vue | Server state, caching |
| Pinia | Vue | Official Vue store |
| Redux Toolkit | React | Predictable, large apps |
| XState | Any | State machines |
| Nanostores | Any | Framework-agnostic |

**Zustand** (recommended for React):
```typescript
import { create } from 'zustand'

interface Store {
  count: number
  increment: () => void
}

const useStore = create<Store>((set) => ({
  count: 0,
  increment: () => set((state) => ({ count: state.count + 1 }))
}))

function Counter() {
  const { count, increment } = useStore()
  return <button onClick={increment}>{count}</button>
}
```

**TanStack Query** (server state):
```typescript
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'

function Users() {
  const { data, isLoading } = useQuery({
    queryKey: ['users'],
    queryFn: () => fetch('/api/users').then(r => r.json()),
    staleTime: 5 * 60 * 1000   // 5 minutes
  })

  if (isLoading) return <div>Loading...</div>
  return <ul>{data?.map(u => <li key={u.id}>{u.name}</li>)}</ul>
}
```

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    User["User"]
    Browser["Browser runtime"]
    Topic["State Management"]
    Api["Application API"]
    State["Data and UI state"]
    User -->|"uses"| Browser
    Browser -->|"renders"| Topic
    Topic -->|"calls"| Api
    Api -->|"updates"| State
```
