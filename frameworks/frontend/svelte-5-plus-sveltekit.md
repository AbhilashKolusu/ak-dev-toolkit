# Svelte 5 + SvelteKit

> Setup notes, examples, and practical guidance for Svelte 5 + SvelteKit. Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Frontend index](README.md)

**Best for**: Compiled, minimal JS output, excellent performance.

```bash
# SvelteKit
npx sv create my-app
cd my-app && npm install && npm run dev
```

**Svelte 5 Runes** (new reactivity system):
```svelte
<script>
  // $state — reactive variable
  let count = $state(0)

  // $derived — computed value
  let doubled = $derived(count * 2)

  // $effect — side effects
  $effect(() => {
    console.log('count changed:', count)
  })

  // $props — component props
  let { name, age = 25 } = $props()
</script>

<button onclick={() => count++}>
  {count} (doubled: {doubled})
</button>
```

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    User["User"]
    Browser["Browser runtime"]
    Topic["Svelte 5 + SvelteKit"]
    Api["Application API"]
    State["Data and UI state"]
    User -->|"uses"| Browser
    Browser -->|"renders"| Topic
    Topic -->|"calls"| Api
    Api -->|"updates"| State
```
