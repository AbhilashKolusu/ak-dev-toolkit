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
