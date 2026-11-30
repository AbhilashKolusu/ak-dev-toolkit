# Full-Stack Frameworks & Stacks — Setup & Reference

Updated: November 2026

> **Version note:** The guides below preserve common full-stack patterns, but framework routing and starter commands change quickly. Use the official current starter and deployment documentation when creating a new project.

| Stack | Official starting point |
|---|---|
| Next.js | [Next.js docs](https://nextjs.org/docs) |
| React Router framework mode / Remix | [React Router docs](https://reactrouter.com/start/framework/installation) |
| SvelteKit | [SvelteKit docs](https://svelte.dev/docs/kit) |
| Nuxt | [Nuxt docs](https://nuxt.com/docs) |
| Astro | [Astro docs](https://docs.astro.build/) |

For a new React full-stack application, check the current React Router framework-mode documentation before using the legacy `create-remix` command shown below.

---

## Individual guides

| Guide | Contents |
|---|---|
| [T3 Stack](t3-stack-typescript-full-stack.md) | TypeScript-first stack combining web UI, API contracts, database access, and validation. |
| [Remix](remix.md) | React routing and server-rendered applications; check current React Router framework guidance. |
| [TanStack Start](tanstack-start.md) | Full-stack React apps using TanStack Router. |
| [SvelteKit](sveltekit.md) | Svelte-based full-stack sites, forms, and server routes. |
| [Nuxt 3](nuxt-3.md) | Vue-based server-rendered, static, and full-stack applications. |
| [RedwoodJS](redwoodjs.md) | Opinionated full-stack React and GraphQL applications. |
| [Backend for Frontend (BFF) with tRPC](backend-for-frontend-bff-with-trpc.md) | Type-safe communication between TypeScript clients and services. |
| [Monorepo Setup (Turborepo)](monorepo-setup-turborepo.md) | Cache and coordinate builds across related packages and applications. |
| [Deployment Platforms](deployment-platforms.md) | Compare hosting options by runtime, build model, region, and operations. |

Full-stack projects commonly share package manifests across UI and server code. Keep server secrets, browser bundles, and deployment configuration distinct; see [package management](../../docs/package-management-and-toolchains.md).

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Browser["Browser client"]
    Topic["Full-Stack Frameworks Stacks - Setup Refer"]
    Server["Server and API"]
    Data["Database or cache"]
    Ops["Telemetry"]
    Browser -->|"uses"| Topic
    Topic -->|"routes to"| Server
    Server -->|"reads or writes"| Data
    Server -->|"emits"| Ops
```
