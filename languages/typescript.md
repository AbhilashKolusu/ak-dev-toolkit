# TypeScript

> JavaScript with a static type system that compiles to JavaScript.

## Set up on macOS

Install Node.js, then add TypeScript to the project rather than relying on a global compiler.

```bash
brew install node
mkdir ts-example && cd ts-example
npm init -y
npm install --save-dev typescript
npx tsc --init
```

## Verify the toolchain

```bash
node --version
npx tsc --version
```

## First program

```typescript
const message: string = "Hello, world!";
console.log(message);
```

## Project guidance

Types disappear at runtime; validate untrusted input with runtime schemas. Keep versions and dependencies project-local where practical.

## Official documentation

- [TypeScript documentation](https://www.typescriptlang.org/docs/)
- [Language catalog](README.md)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Author["Developer"]
    Source["Source files"]
    Topic["TypeScript"]
    Deps["Project packages and tools"]
    Target["Program library or runtime"]
    Author -->|"writes"| Source
    Source -->|"uses"| Topic
    Topic -->|"combines with"| Deps
    Deps -->|"builds or runs"| Target
```
