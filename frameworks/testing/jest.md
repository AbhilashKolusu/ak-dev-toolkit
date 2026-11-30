# Jest

> JavaScript test runner with support for assertions, mocks, and coverage. Check your framework's current guidance before selecting a runner.

**Category:** [Testing index](README.md)

## Start here

- [Jest documentation](https://jestjs.io/docs/getting-started)
- Review the current setup guide for your JavaScript module system and framework.
- For TypeScript, choose a currently supported transform or compile step; TypeScript execution is not implicit in every Jest setup.
- Prefer the test runner recommended by your application framework when it provides one.

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Code["Application code"]
    Topic["Jest"]
    Runner["Test runner"]
    Report["Test results"]
    Ci["CI workflow"]
    Code -->|"is checked by"| Topic
    Topic -->|"configures"| Runner
    Runner -->|"produces"| Report
    Report -->|"gates"| Ci
```
