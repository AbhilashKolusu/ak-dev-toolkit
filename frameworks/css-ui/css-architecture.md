# CSS Architecture

> Setup notes, examples, and practical guidance for CSS Architecture. Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Css Ui index](README.md)

## CSS Modules (built into Next.js/Vite)
```css
/* Button.module.css */
.button {
  padding: 0.5rem 1rem;
  background: var(--color-primary);
  border-radius: 0.5rem;
}

.button:hover {
  opacity: 0.9;
}
```

```tsx
import styles from './Button.module.css'
<button className={styles.button}>Click</button>
```

## CSS Variables for theming
```css
:root {
  --color-primary: #3b82f6;
  --color-background: #ffffff;
  --color-text: #1f2937;
  --radius: 0.5rem;
  --shadow: 0 1px 3px rgba(0,0,0,0.1);
}

[data-theme="dark"] {
  --color-background: #0f172a;
  --color-text: #f8fafc;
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
    Topic["CSS Architecture"]
    Api["Application API"]
    State["Data and UI state"]
    User -->|"uses"| Browser
    Browser -->|"renders"| Topic
    Topic -->|"calls"| Api
    Api -->|"updates"| State
```
