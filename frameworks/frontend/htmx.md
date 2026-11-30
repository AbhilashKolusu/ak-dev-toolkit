# HTMX

> HTML attributes for triggering requests and swapping server-rendered HTML into a page.

**Category:** [Frontend index](README.md)

## When it fits

- A server-rendered application needs interactive partial updates without adopting a large client application.
- HTML responses are a natural contract between the server and browser.

## Trade-offs to evaluate

- Keep request and response behavior accessible, navigable, and testable.
- Decide how client-side state, history, validation, and progressive enhancement will work.
- It complements backend frameworks; it does not replace server-side authorization or validation.

## Start here

- [HTMX documentation](https://htmx.org/docs/)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    User["User"]
    Browser["Browser runtime"]
    Topic["HTMX"]
    Api["Application API"]
    State["Data and UI state"]
    User -->|"uses"| Browser
    Browser -->|"renders"| Topic
    Topic -->|"calls"| Api
    Api -->|"updates"| State
```
