# RedwoodJS

> Setup notes, examples, and practical guidance for RedwoodJS. Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Fullstack index](README.md)

**Best for**: React + GraphQL + Prisma, batteries-included.

```bash
yarn create redwood-app my-app --typescript
cd my-app && yarn redwood dev
```

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Browser["Browser client"]
    Topic["RedwoodJS"]
    Server["Server and API"]
    Data["Database or cache"]
    Ops["Telemetry"]
    Browser -->|"uses"| Topic
    Topic -->|"routes to"| Server
    Server -->|"reads or writes"| Data
    Server -->|"emits"| Ops
```
