# React 19

> Setup notes, examples, and practical guidance for React 19. Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Frontend index](README.md)

**Best for**: Component-based UIs, SPAs, library of choice for Next.js/Remix.

```bash
npm create vite@latest my-app -- --template react-ts
cd my-app && npm install && npm run dev
```

**React 19 new features**:
```typescript
// use() hook — read promises and context
import { use, Suspense } from 'react'

function UserName({ userPromise }: { userPromise: Promise<User> }) {
  const user = use(userPromise)   // unwraps promise in render
  return <span>{user.name}</span>
}

// useActionState — form actions
import { useActionState } from 'react'

function Form() {
  const [state, formAction, isPending] = useActionState(
    async (prevState, formData) => {
      const result = await submitForm(formData)
      return result
    },
    null
  )
  return (
    <form action={formAction}>
      <input name="email" />
      <button disabled={isPending}>Submit</button>
    </form>
  )
}

// useOptimistic — optimistic UI updates
import { useOptimistic } from 'react'

function TodoList({ todos, addTodo }) {
  const [optimisticTodos, addOptimistic] = useOptimistic(
    todos,
    (state, newTodo) => [...state, newTodo]
  )
}
```

---
