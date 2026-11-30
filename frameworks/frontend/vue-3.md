# Vue 3

> Setup notes, examples, and practical guidance for Vue 3. Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Frontend index](README.md)

**Best for**: Progressive enhancement, gradual adoption, Composition API.

```bash
npm create vue@latest my-app
cd my-app && npm install && npm run dev
```

**Composition API**:
```vue
<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'

const count = ref(0)
const doubled = computed(() => count.value * 2)

function increment() {
  count.value++
}

onMounted(() => {
  console.log('mounted')
})
</script>

<template>
  <button @click="increment">{{ count }} ({{ doubled }})</button>
</template>
```

**Vue 3.5 features**:
- `useTemplateRef()` — reactive template refs
- `useId()` — unique IDs for SSR
- Deferred Teleport
- `onWatcherCleanup()`

---
