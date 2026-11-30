# Cypress

> Setup notes, examples, and practical guidance for Cypress. Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Testing index](README.md)

```bash
npm install -D cypress
npx cypress open
```

```typescript
// cypress/e2e/login.cy.ts
describe('Login', () => {
  beforeEach(() => {
    cy.visit('/login')
  })

  it('logs in successfully', () => {
    cy.get('[data-testid="email"]').type('user@example.com')
    cy.get('[data-testid="password"]').type('password123')
    cy.get('button[type="submit"]').click()
    cy.url().should('include', '/dashboard')
  })

  it('intercepts API', () => {
    cy.intercept('GET', '/api/users', { fixture: 'users.json' }).as('getUsers')
    cy.visit('/users')
    cy.wait('@getUsers')
    cy.contains('Alice').should('exist')
  })
})
```

---
