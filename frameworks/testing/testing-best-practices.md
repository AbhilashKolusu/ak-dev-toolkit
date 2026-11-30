# Testing Best Practices

> Setup notes, examples, and practical guidance for Testing Best Practices. Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Testing index](README.md)

## Test pyramid

```mermaid
flowchart BT
    Unit[Many fast unit tests]
    Integration[Some integration and contract tests]
    E2E[Few high-value end-to-end tests]
    Unit --> Integration --> E2E
```

## Testing checklist
- [ ] Happy path works
- [ ] Error cases handled (400, 404, 500)
- [ ] Auth/permissions enforced
- [ ] Edge cases (empty list, max length, special chars)
- [ ] Performance (timeout, concurrent requests)
- [ ] Accessibility (ARIA roles, keyboard nav)

## Mock strategies
```typescript
// Mock a module
vi.mock('@/lib/db', () => ({
  db: { user: { findMany: vi.fn().mockResolvedValue([]) } }
}))

// Mock a single function
const mockFetch = vi.spyOn(global, 'fetch').mockResolvedValue({
  ok: true,
  json: () => Promise.resolve({ data: [] })
} as Response)

// Mock timers
vi.useFakeTimers()
vi.advanceTimersByTime(1000)
vi.useRealTimers()
```

## CI configuration
```yaml
# .github/workflows/test.yml
name: Tests
on: [push, pull_request]

jobs:
  unit:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: { node-version: '22' }
      - run: npm ci
      - run: npm test -- --coverage

  e2e:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: { node-version: '22' }
      - run: npm ci
      - run: npx playwright install --with-deps
      - run: npm run build
      - run: npx playwright test
      - uses: actions/upload-artifact@v4
        if: failure()
        with:
          name: playwright-report
          path: playwright-report/
```
