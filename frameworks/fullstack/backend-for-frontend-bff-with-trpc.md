# Backend for Frontend (BFF) with tRPC

> Setup notes, examples, and practical guidance for Backend for Frontend (BFF) with tRPC. Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Fullstack index](README.md)

**No Remix/Next.js — standalone tRPC server + React client**:

```bash
# Server
npm install @trpc/server zod express cors

# Client
npm install @trpc/client @trpc/react-query @tanstack/react-query
```

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Browser["Browser client"]
    Topic["Backend for Frontend BFF with tRPC"]
    Server["Server and API"]
    Data["Database or cache"]
    Ops["Telemetry"]
    Browser -->|"uses"| Topic
    Topic -->|"routes to"| Server
    Server -->|"reads or writes"| Data
    Server -->|"emits"| Ops
```
