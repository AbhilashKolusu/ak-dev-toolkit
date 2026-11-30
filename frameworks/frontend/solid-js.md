# Solid.js

> Setup notes, examples, and practical guidance for Solid.js. Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Frontend index](README.md)

**Best for**: Fine-grained reactivity, no virtual DOM, fastest renders.

```bash
npx degit solidjs/templates/ts my-app
cd my-app && npm install && npm run dev
```

```typescript
import { createSignal, createEffect, createMemo } from 'solid-js'

function Counter() {
  const [count, setCount] = createSignal(0)
  const doubled = createMemo(() => count() * 2)

  createEffect(() => console.log(count()))

  return <button onClick={() => setCount(c => c + 1)}>{count()} / {doubled()}</button>
}
```

---
