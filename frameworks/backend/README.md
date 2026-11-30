# Backend Frameworks — Setup & Reference

Updated: November 2026

> **Version note:** Examples are reference patterns and may use APIs from the versions current when written. Use official release notes and generated project defaults before copying them into a new service.

For small edge-compatible services, also evaluate [Hono](https://hono.dev/) and the current [Deno](https://docs.deno.com/runtime/) or [Bun](https://bun.sh/docs) runtime support. Prefer Node.js LTS for a conservative JavaScript server baseline; check [Node.js release status](https://nodejs.org/en/about/previous-releases). Avoid selecting a framework from microbenchmark rankings alone: deployment compatibility, ecosystem, and maintainability usually matter more.

---

## Individual guides

| Guide | Contents |
|---|---|
| [FastAPI (Python) — Recommended](fastapi-python-recommended.md) | Typed, OpenAPI-first APIs; common in Python services and AI/data applications. |
| [Django + DRF (Python)](django-plus-drf-python.md) | Integrated web apps and REST APIs that benefit from Django's ORM, admin, and auth. |
| [Express.js (Node.js)](express-js-node-js.md) | Minimal HTTP services and middleware-heavy Node applications. |
| [NestJS (TypeScript)](nestjs-typescript.md) | Structured, dependency-injected APIs for larger TypeScript teams. |
| [Hono (TypeScript/Edge)](hono-typescript-edge.md) | Small APIs targeting Node, edge, and other supported JavaScript runtimes. |
| [ASP.NET Core](aspnet-core.md) | .NET web APIs and services. |
| [Spring Boot](spring-boot.md) | JVM-based services and APIs. |
| [Laravel](laravel.md) | PHP web applications and APIs. |
| [Ruby on Rails](ruby-on-rails.md) | Ruby web applications and APIs. |
| [Go Fiber](go-fiber.md) | Fast Go HTTP APIs with an Express-like development style. |
| [Fastify (Node.js)](fastify-node-js.md) | Schema-aware Node services with a plugin-oriented architecture. |
| [Axum (Rust)](axum-rust.md) | Typed asynchronous Rust APIs built around the Tokio ecosystem. |
| [Docker for any backend](dockerizing-backends.md) | Package services consistently for local development, CI, and deployment. |
| [API Design Best Practices](api-design-best-practices.md) | Choose HTTP, GraphQL, gRPC, or typed RPC contracts based on client needs. |

Most backend frameworks use their language's project package manager; see [the package ecosystem map](../../docs/package-management-and-toolchains.md). Validate the framework's runtime and hosting support before selecting an edge or serverless target.
| [GraphQL](graphql.md) | Query-oriented API schema and resolver patterns. |
| [gRPC](grpc.md) | Contract-first remote procedure calls. |
| [tRPC](trpc.md) | End-to-end typed TypeScript APIs. |

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Client["Client or event"]
    Topic["Backend Frameworks - Setup Reference"]
    Service["Application services"]
    Data["Database or queue"]
    Ops["Logs and metrics"]
    Client -->|"calls"| Topic
    Topic -->|"routes to"| Service
    Service -->|"reads or writes"| Data
    Service -->|"emits"| Ops
```
