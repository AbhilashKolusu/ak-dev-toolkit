# Angular

> Setup notes, examples, and practical guidance for Angular. Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Frontend index](README.md)

**Best for**: Enterprise SPAs, large teams, strict TypeScript.

```bash
npm install -g @angular/cli
ng new my-app --routing --style scss
cd my-app && ng serve
```

**Angular 19 APIs in this example**:
- Standalone components (no NgModule)
- Signal-based reactivity
- Zoneless change detection

```typescript
import { Component, signal, computed } from '@angular/core'

@Component({
  selector: 'app-root',
  standalone: true,
  template: `
    <button (click)="increment()">{{ count() }}</button>
    <p>Doubled: {{ doubled() }}</p>
  `
})
export class AppComponent {
  count = signal(0)
  doubled = computed(() => this.count() * 2)

  increment() {
    this.count.update(n => n + 1)
  }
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
    Topic["Angular"]
    Api["Application API"]
    State["Data and UI state"]
    User -->|"uses"| Browser
    Browser -->|"renders"| Topic
    Topic -->|"calls"| Api
    Api -->|"updates"| State
```
