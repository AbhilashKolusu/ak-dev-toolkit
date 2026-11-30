# Testing Library

> UI testing utilities that encourage assertions based on accessible, user-visible behavior.

**Category:** [Testing index](README.md)

## Start here

- [Testing Library documentation](https://testing-library.com/docs/)
- Use role, label, and visible-text queries where possible; avoid coupling tests to component internals.
- Select the package for your UI framework, such as React Testing Library for React.

```tsx
import { render, screen } from '@testing-library/react'
import { expect, test } from 'vitest'
import { Greeting } from './Greeting'

test('shows a greeting', () => {
  render(<Greeting name="Ada" />)
  expect(screen.getByRole('heading', { name: 'Hello, Ada' })).toBeTruthy()
})
```

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Code["Application code"]
    Topic["Testing Library"]
    Runner["Test runner"]
    Report["Test results"]
    Ci["CI workflow"]
    Code -->|"is checked by"| Topic
    Topic -->|"configures"| Runner
    Runner -->|"produces"| Report
    Report -->|"gates"| Ci
```
