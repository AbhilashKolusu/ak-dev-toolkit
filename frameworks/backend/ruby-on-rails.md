# Ruby on Rails

> Full-stack Ruby framework built around convention over configuration.

**Category:** [Backend index](README.md)

## When it fits

- A team wants to ship conventional database-backed web applications quickly.
- Rails conventions and its integrated routing, persistence, jobs, and testing fit the product.

## Trade-offs to evaluate

- Check the current Rails and Ruby support matrices.
- Keep framework conventions visible to new contributors and avoid unnecessary abstractions.
- Evaluate background jobs, database migrations, and deployment requirements early.

## Start here

- [Ruby on Rails Guides](https://guides.rubyonrails.org/)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Client["Client or event"]
    Topic["Ruby on Rails"]
    Service["Application services"]
    Data["Database or queue"]
    Ops["Logs and metrics"]
    Client -->|"calls"| Topic
    Topic -->|"routes to"| Service
    Service -->|"reads or writes"| Data
    Service -->|"emits"| Ops
```
