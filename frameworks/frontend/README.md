# Frontend Frameworks — Setup & Reference

Updated: November 2026

> **Version note:** The examples below illustrate common patterns, not a promise that every snippet matches the latest release. For new projects, start with the framework's current official guide and generated defaults.

| Framework | Official starting point |
|---|---|
| Next.js | [Next.js docs](https://nextjs.org/docs) |
| React | [React docs](https://react.dev/learn) |
| Vue | [Vue docs](https://vuejs.org/guide/) |
| Svelte / SvelteKit | [Svelte docs](https://svelte.dev/docs) |
| Astro | [Astro docs](https://docs.astro.build/) |
| Angular | [Angular docs](https://angular.dev/overview) |
| Vite | [Vite docs](https://vite.dev/guide/) |

---

## Individual guides

| Guide | Contents |
|---|---|
| [Next.js (App Router)](next-js-app-router.md) | React applications with routing, server rendering, and full-stack features. |
| [React 19](react-19.md) | Component-based web UIs with a broad library and hosting ecosystem. |
| [Vue 3](vue-3.md) | Progressive UI development, from embedded components to full applications. |
| [Svelte 5 + SvelteKit](svelte-5-plus-sveltekit.md) | Compiled UI components and a full-stack route/build framework. |
| [Astro](astro.md) | Content-focused sites with interactive islands when needed. |
| [Angular](angular.md) | Opinionated TypeScript applications with integrated routing and forms. |
| [Solid.js](solid-js.md) | Fine-grained reactive interfaces and performance-sensitive web UIs. |
| [HTMX](htmx.md) | Server-driven HTML interactions with minimal client JavaScript. |
| [Alpine.js](alpine-js.md) | Lightweight declarative interactions in HTML. |
| [Qwik](qwik.md) | Resumable web applications and lazy-loaded execution. |
| [Lit](lit.md) | Standards-based Web Components. |
| [Vite (Build Tool)](vite-build-tool.md) | Fast local development and production builds for modern web projects. |
| [State Management](state-management.md) | Select local, shared, server, and URL state patterns by application need. |

These projects typically share the Node package ecosystem, but their server runtimes and deployment targets differ. See [Package Management and Toolchains](../../docs/package-management-and-toolchains.md) and [Development Platforms](../../docs/platforms-and-workflows.md).

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    User["User"]
    Browser["Browser runtime"]
    Topic["Frontend Frameworks - Setup Reference"]
    Api["Application API"]
    State["Data and UI state"]
    User -->|"uses"| Browser
    Browser -->|"renders"| Topic
    Topic -->|"calls"| Api
    Api -->|"updates"| State
```
