# Lit

> Small library for building interoperable UI components with standard Web Components.

**Category:** [Frontend index](README.md)

## When it fits

- Components need to work across frameworks or inside a standards-based design system.
- The team values browser-native custom elements and a small component abstraction.

## Trade-offs to evaluate

- Check framework interoperability, server rendering, styling, and form behavior for target browsers.
- Establish component API and accessibility conventions before growing a shared library.
- A full application framework may be more productive for a complete application.

## Start here

- [Lit documentation](https://lit.dev/docs/)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    User["User"]
    Browser["Browser runtime"]
    Topic["Lit"]
    Api["Application API"]
    State["Data and UI state"]
    User -->|"uses"| Browser
    Browser -->|"renders"| Topic
    Topic -->|"calls"| Api
    Api -->|"updates"| State
```
