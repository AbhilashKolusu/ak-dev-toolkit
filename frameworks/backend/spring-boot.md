# Spring Boot

> Opinionated JVM framework for production-oriented Java and Kotlin services.

**Category:** [Backend index](README.md)

## When it fits

- The codebase uses Java or Kotlin and benefits from Spring's application and integration ecosystem.
- Teams need conventions for configuration, web APIs, data access, and operational health.

## Trade-offs to evaluate

- Choose a supported Java and Spring Boot release pair and pin build plugin versions.
- Add only the integrations the service needs; review startup time and memory for constrained deployments.
- Test security, database migrations, and health checks in the deployed runtime.

## Start here

- [Spring Boot documentation](https://docs.spring.io/spring-boot/)
- [Spring Initializr](https://start.spring.io/)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Client["Client or event"]
    Topic["Spring Boot"]
    Service["Application services"]
    Data["Database or queue"]
    Ops["Logs and metrics"]
    Client -->|"calls"| Topic
    Topic -->|"routes to"| Service
    Service -->|"reads or writes"| Data
    Service -->|"emits"| Ops
```
