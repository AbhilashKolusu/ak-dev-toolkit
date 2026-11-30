# JavaScript

> The browser language and a widely used runtime language through Node.js.

## Set up on macOS

Install a supported Node.js release; use the Node setup guide for version managers and package-manager choices.

```bash
brew install node
```

## Verify the toolchain

```bash
node --version
npm --version
```

## First program

```javascript
console.log("Hello, world!")
```

## Project guidance

Choose one package manager per project and commit its lockfile. Keep versions and dependencies project-local where practical.

## Official documentation

- [JavaScript documentation](https://developer.mozilla.org/docs/Web/JavaScript)
- [Language catalog](README.md)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Author["Developer"]
    Source["Source files"]
    Topic["JavaScript"]
    Deps["Project packages and tools"]
    Target["Program library or runtime"]
    Author -->|"writes"| Source
    Source -->|"uses"| Topic
    Topic -->|"combines with"| Deps
    Deps -->|"builds or runs"| Target
```
