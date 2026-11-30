# Laravel

> PHP application framework with integrated routing, ORM, queues, validation, and templating.

**Category:** [Backend index](README.md)

## When it fits

- The team is productive in PHP and wants a cohesive web application toolkit.
- Common application needs can use Laravel conventions and maintained packages.

## Trade-offs to evaluate

- Verify PHP and Laravel support windows before choosing a runtime.
- Decide whether a server-rendered application, API, or hybrid approach best fits the product.
- Review queue, cache, storage, and database drivers for the intended hosting environment.

## Start here

- [Laravel documentation](https://laravel.com/docs)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Client["Client or event"]
    Topic["Laravel"]
    Service["Application services"]
    Data["Database or queue"]
    Ops["Logs and metrics"]
    Client -->|"calls"| Topic
    Topic -->|"routes to"| Service
    Service -->|"reads or writes"| Data
    Service -->|"emits"| Ops
```
