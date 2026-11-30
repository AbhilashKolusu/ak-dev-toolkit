# State Management for Mobile

> Setup notes, examples, and practical guidance for State Management for Mobile. Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Mobile index](README.md)

| Library | Framework | When to Use |
|---|---|---|
| Zustand | React Native | Simple global state |
| TanStack Query | React Native | Server state, API caching |
| Redux Toolkit | React Native | Complex state, large apps |
| Jotai | React Native | Atomic state |
| Riverpod | Flutter | Flutter recommended |
| BLoC / Cubit | Flutter | Event-driven state |
| GetX | Flutter | All-in-one (state + routes) |

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    User["Mobile user"]
    App["Mobile application"]
    Topic["State Management for Mobile"]
    Native["Native platform services"]
    Api["Backend API"]
    User -->|"uses"| App
    App -->|"runs with"| Topic
    Topic -->|"bridges to"| Native
    App -->|"communicates with"| Api
```
