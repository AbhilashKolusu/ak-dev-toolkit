# Vitest (Recommended for Vite/Next.js projects)

> Setup notes, examples, and practical guidance for Vitest (Recommended for Vite/Next.js projects). Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Testing index](README.md)

```bash
npm install -D vitest @vitest/ui happy-dom @testing-library/react
```

**`vitest.config.ts`**:
```typescript
import { defineConfig } from 'vitest/config'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  test: {
    environment: 'happy-dom',
    globals: true,
    setupFiles: ['./src/test/setup.ts'],
    coverage: {
      provider: 'v8',
      reporter: ['text', 'lcov']
    }
  }
})
```

**Writing tests**:
```typescript
import { describe, it, expect, vi, beforeEach } from 'vitest'
import { render, screen, fireEvent } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { Counter } from './Counter'

describe('Counter', () => {
  it('starts at zero', () => {
    render(<Counter />)
    expect(screen.getByText('Count: 0')).toBeInTheDocument()
  })

  it('increments on click', async () => {
    const user = userEvent.setup()
    render(<Counter />)
    await user.click(screen.getByRole('button', { name: /increment/i }))
    expect(screen.getByText('Count: 1')).toBeInTheDocument()
  })

  it('calls onMax when reaches max', async () => {
    const onMax = vi.fn()
    const user = userEvent.setup()
    render(<Counter max={1} onMax={onMax} />)
    await user.click(screen.getByRole('button', { name: /increment/i }))
    expect(onMax).toHaveBeenCalledOnce()
  })
})
```

```bash
npx vitest          # watch mode
npx vitest run      # single run
npx vitest --ui     # visual UI at http://localhost:51204
npx vitest coverage # coverage report
```

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Code["Application code"]
    Topic["Vitest Recommended for Vite/Next.js projec"]
    Runner["Test runner"]
    Report["Test results"]
    Ci["CI workflow"]
    Code -->|"is checked by"| Topic
    Topic -->|"configures"| Runner
    Runner -->|"produces"| Report
    Report -->|"gates"| Ci
```
