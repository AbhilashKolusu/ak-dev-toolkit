# Testing Frameworks — Setup & Reference

Updated: November 2026

Use the test runner recommended by the framework and keep tests close to observable behavior. Add fast unit tests, targeted integration tests for boundaries, and a small set of high-value browser journeys.

| Area | Official guide |
|---|---|
| Vitest | [Vitest docs](https://vitest.dev/guide/) |
| Playwright | [Playwright docs](https://playwright.dev/docs/intro) |
| pytest | [pytest docs](https://docs.pytest.org/) |
| Testing Library | [Testing Library docs](https://testing-library.com/docs/) |

---

## Individual guides

| Guide | Contents |
|---|---|
| [Vitest (Recommended for Vite/Next.js projects)](vitest-recommended-for-vite-next-js-projects.md) | Fast unit and component testing for modern JavaScript/TypeScript projects. |
| [Playwright — E2E Testing](playwright-e2e-testing.md) | Browser journeys across supported browser engines and operating systems. |
| [Cypress](cypress.md) | Interactive browser testing and debugging for web applications. |
| [pytest](pytest.md) | Python unit, integration, and fixture-driven testing. |
| [Jest](jest.md) | Established JavaScript testing for projects already using its ecosystem. |
| [Testing Library](testing-library.md) | Test UI through user-visible roles and interactions. |
| [Testing Best Practices](testing-best-practices.md) | Layer tests by risk, feedback speed, and observable behavior. |

Install test runners as project development dependencies and keep the lockfile committed; see [Package Management and Toolchains](../../docs/package-management-and-toolchains.md).

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Code["Application code"]
    Topic["Testing Frameworks - Setup Reference"]
    Runner["Test runner"]
    Report["Test results"]
    Ci["CI workflow"]
    Code -->|"is checked by"| Topic
    Topic -->|"configures"| Runner
    Runner -->|"produces"| Report
    Report -->|"gates"| Ci
```
