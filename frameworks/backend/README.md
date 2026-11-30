# Backend Frameworks — Setup & Reference

Updated: November 2026

> **Version note:** Examples are reference patterns and may use APIs from the versions current when written. Use official release notes and generated project defaults before copying them into a new service.

For small edge-compatible services, also evaluate [Hono](https://hono.dev/) and the current [Deno](https://docs.deno.com/runtime/) or [Bun](https://bun.sh/docs) runtime support. Prefer Node.js LTS for a conservative JavaScript server baseline; check [Node.js release status](https://nodejs.org/en/about/previous-releases). Avoid selecting a framework from microbenchmark rankings alone: deployment compatibility, ecosystem, and maintainability usually matter more.

---

## Individual guides

| Guide | Contents |
|---|---|
| [FastAPI (Python) — Recommended](fastapi-python-recommended.md) | Setup notes and examples. |
| [Django + DRF (Python)](django-plus-drf-python.md) | Setup notes and examples. |
| [Express.js (Node.js)](express-js-node-js.md) | Setup notes and examples. |
| [NestJS (TypeScript)](nestjs-typescript.md) | Setup notes and examples. |
| [Hono (TypeScript/Edge)](hono-typescript-edge.md) | Setup notes and examples. |
| [ASP.NET Core](aspnet-core.md) | .NET web APIs and services. |
| [Spring Boot](spring-boot.md) | JVM-based services and APIs. |
| [Laravel](laravel.md) | PHP web applications and APIs. |
| [Ruby on Rails](ruby-on-rails.md) | Ruby web applications and APIs. |
| [Go Fiber](go-fiber.md) | Setup notes and examples. |
| [Fastify (Node.js)](fastify-node-js.md) | Setup notes and examples. |
| [Axum (Rust)](axum-rust.md) | Setup notes and examples. |
| [Docker for any backend](dockerizing-backends.md) | Setup notes and examples. |
| [API Design Best Practices](api-design-best-practices.md) | Setup notes and examples. |
| [GraphQL](graphql.md) | Query-oriented API schema and resolver patterns. |
| [gRPC](grpc.md) | Contract-first remote procedure calls. |
| [tRPC](trpc.md) | End-to-end typed TypeScript APIs. |
