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
