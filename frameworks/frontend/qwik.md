# Qwik

> Web framework designed around resumability and fine-grained loading of application code.

**Category:** [Frontend index](README.md)

## When it fits

- Initial page responsiveness and limiting client-side JavaScript are central requirements.
- The team is comfortable with Qwik's component model and serialization constraints.

## Trade-offs to evaluate

- Prototype real user journeys; framework performance depends on application design and hosting.
- Review ecosystem maturity, integrations, and team familiarity against established alternatives.
- Measure real-user performance rather than relying only on framework claims.

## Start here

- [Qwik documentation](https://qwik.dev/docs/)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    User["User"]
    Browser["Browser runtime"]
    Topic["Qwik"]
    Api["Application API"]
    State["Data and UI state"]
    User -->|"uses"| Browser
    Browser -->|"renders"| Topic
    Topic -->|"calls"| Api
    Api -->|"updates"| State
```
