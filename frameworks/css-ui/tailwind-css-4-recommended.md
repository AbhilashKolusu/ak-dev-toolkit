# Tailwind CSS 4 — Recommended

> Setup notes, examples, and practical guidance for Tailwind CSS 4 — Recommended. Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Css Ui index](README.md)

**Best for**: Utility-first CSS, rapid development, consistent design.

```bash
npm install tailwindcss @tailwindcss/vite

# For Next.js
npm install tailwindcss postcss autoprefixer
npx tailwindcss init -p
```

**Tailwind CSS v4 changes** (CSS-first config):
```css
/* app/globals.css — no more tailwind.config.js needed */
@import "tailwindcss";

@theme {
  --color-brand: oklch(60% 0.2 250);
  --font-display: "Inter", sans-serif;
  --radius-lg: 0.75rem;
}
```

**Usage**:
```tsx
<div className="flex min-h-screen items-center justify-center bg-gray-50 dark:bg-gray-900">
  <div className="w-full max-w-md rounded-2xl bg-white p-8 shadow-xl dark:bg-gray-800">
    <h1 className="mb-6 text-3xl font-bold text-gray-900 dark:text-white">
      Hello World
    </h1>
    <button className="w-full rounded-lg bg-blue-600 px-4 py-3 font-semibold text-white
                       hover:bg-blue-700 active:scale-95 transition-all duration-150">
      Click me
    </button>
  </div>
</div>
```

**Tailwind plugins**:
```bash
npm install @tailwindcss/forms @tailwindcss/typography @tailwindcss/aspect-ratio
```

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    User["User"]
    Browser["Browser runtime"]
    Topic["Tailwind CSS 4 - Recommended"]
    Api["Application API"]
    State["Data and UI state"]
    User -->|"uses"| Browser
    Browser -->|"renders"| Topic
    Topic -->|"calls"| Api
    Api -->|"updates"| State
```
