# CSS & UI Frameworks — Setup & Reference

Updated: November 2026

> **Version note:** Component APIs and framework integrations change. Check the current library documentation and accessibility guidance before adopting a component package.

| Tool | Official guide |
|---|---|
| Tailwind CSS | [Tailwind docs](https://tailwindcss.com/docs) |
| shadcn/ui | [shadcn/ui docs](https://ui.shadcn.com/docs) |
| Radix UI | [Radix Primitives](https://www.radix-ui.com/primitives/docs/overview/introduction) |
| Motion for React | [Motion docs](https://motion.dev/docs/react) |
| Mantine | [Mantine docs](https://mantine.dev/) |
| Material UI | [MUI docs](https://mui.com/material-ui/getting-started/) |

---

## Individual guides

| Guide | Contents |
|---|---|
| [Tailwind CSS 4 — Recommended](tailwind-css-4-recommended.md) | Utility-first styling and design tokens for web applications. |
| [shadcn/ui](shadcn-ui-react-ui-components.md) | Copy-owned React components built on accessible primitives. |
| [Radix UI (Headless Primitives)](radix-ui-headless-primitives.md) | Accessible interaction primitives when visual styling is application-owned. |
| [Framer Motion](framer-motion.md) | Motion and transitions for React interfaces. |
| [DaisyUI](daisyui.md) | Ready-made component classes for Tailwind projects. |
| [Mantine](mantine.md) | React components and hooks for product and dashboard UIs. |
| [Chakra UI v3](chakra-ui-v3.md) | Accessible React components with a design-system layer. |
| [Ant Design 5](ant-design-5.md) | Comprehensive React components for enterprise and data-heavy interfaces. |
| [Material UI (MUI) v6](material-ui-mui-v6.md) | React components based on Google's Material Design language. |
| [CSS Architecture](css-architecture.md) | Organize styles, tokens, layers, and component boundaries as a project grows. |
| [Design Systems Comparison](design-systems-comparison.md) | Compare component ownership, accessibility, theming, and maintenance trade-offs. |

Most options are installed as project-local JavaScript packages. Check the framework peer-dependency range, accessibility behavior, license, and upgrade path before adoption.

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    User["User"]
    Browser["Browser runtime"]
    Topic["CSS UI Frameworks - Setup Reference"]
    Api["Application API"]
    State["Data and UI state"]
    User -->|"uses"| Browser
    Browser -->|"renders"| Topic
    Topic -->|"calls"| Api
    Api -->|"updates"| State
```
