# Gleam

> A typed functional language that compiles to Erlang or JavaScript.

## Set up on macOS

Install using the current Gleam macOS instructions; Erlang/OTP is needed for the Erlang target.

```bash
brew install gleam
```

## Verify the toolchain

```bash
gleam --version
```

## First program

```gleam
import gleam/io

pub fn main() {
  io.println("Hello, world!")
}
```

## Project guidance

Choose the target runtime deliberately and verify its deployment ecosystem. Keep versions and dependencies project-local where practical.

## Official documentation

- [Gleam documentation](https://gleam.run/documentation/)
- [Language catalog](README.md)
