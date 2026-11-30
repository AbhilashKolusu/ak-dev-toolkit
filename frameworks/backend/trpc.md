# tRPC

> End-to-end typed procedure calls for TypeScript applications that share client and server types.

**Category:** [Backend index](README.md)

## When it fits

- Client and server are both TypeScript and can share validated procedure definitions.
- The application benefits from inferred types without maintaining a separate API schema.

## Trade-offs to evaluate

- It is less suitable as a language-neutral public contract for independent clients.
- Keep input validation at the server boundary and enforce authorization in procedures.
- Confirm adapter and framework support for the chosen runtime.

## Start here

- [tRPC documentation](https://trpc.io/docs)
