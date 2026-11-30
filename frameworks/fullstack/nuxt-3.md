# Nuxt 3

> Setup notes, examples, and practical guidance for Nuxt 3. Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Fullstack index](README.md)

**Best for**: Vue full-stack, SSR/SSG, auto-imports, zero-config.

```bash
npx nuxi@latest init my-app
cd my-app && npm run dev
```

**Server API routes**:
```typescript
// server/api/users/index.get.ts
export default defineEventHandler(async (event) => {
  return await db.user.findMany()
})

// server/api/users/index.post.ts
export default defineEventHandler(async (event) => {
  const body = await readBody(event)
  return await db.user.create({ data: body })
})
```

**Composables (auto-imported)**:
```vue
<!-- pages/users.vue -->
<script setup lang="ts">
const { data: users, refresh } = await useFetch('/api/users')
const newName = ref('')

async function createUser() {
  await $fetch('/api/users', {
    method: 'POST',
    body: { name: newName.value }
  })
  await refresh()
  newName.value = ''
}
</script>

<template>
  <ul>
    <li v-for="user in users" :key="user.id">{{ user.name }}</li>
  </ul>
  <input v-model="newName" />
  <button @click="createUser">Add</button>
</template>
```

---
