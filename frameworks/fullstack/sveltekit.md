# SvelteKit

> Setup notes, examples, and practical guidance for SvelteKit. Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Fullstack index](README.md)

**Best for**: Svelte full-stack, excellent DX, minimal JS shipped.

```bash
npx sv create my-app
# Choose: SvelteKit minimal, TypeScript, Tailwind

cd my-app && npm run dev
```

**Route with server load + form actions**:
```typescript
// src/routes/users/+page.server.ts
import type { PageServerLoad, Actions } from './$types'
import { fail, redirect } from '@sveltejs/kit'

export const load: PageServerLoad = async ({ locals }) => {
  const users = await db.user.findMany()
  return { users }
}

export const actions: Actions = {
  create: async ({ request }) => {
    const data = await request.formData()
    const name = data.get('name') as string

    if (!name) return fail(400, { error: 'Name required' })

    await db.user.create({ data: { name } })
    throw redirect(303, '/users')
  }
}
```

```svelte
<!-- src/routes/users/+page.svelte -->
<script lang="ts">
  import { enhance } from '$app/forms'
  export let data
  export let form
</script>

<ul>
  {#each data.users as user}
    <li>{user.name}</li>
  {/each}
</ul>

<form method="POST" action="?/create" use:enhance>
  <input name="name" required />
  {#if form?.error}
    <p class="text-red-500">{form.error}</p>
  {/if}
  <button type="submit">Add User</button>
</form>
```

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Browser["Browser client"]
    Topic["SvelteKit"]
    Server["Server and API"]
    Data["Database or cache"]
    Ops["Telemetry"]
    Browser -->|"uses"| Topic
    Topic -->|"routes to"| Server
    Server -->|"reads or writes"| Data
    Server -->|"emits"| Ops
```
