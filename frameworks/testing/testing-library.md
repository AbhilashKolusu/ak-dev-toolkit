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
