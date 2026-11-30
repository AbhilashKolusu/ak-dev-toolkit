# WebAssembly

> A portable binary format and execution target; it is not itself a source programming language.

## Set up on macOS

Install a runtime such as Wasmtime for local execution. Compile to Wasm from a supported source language.

```bash
brew install wasmtime
```

## Verify the toolchain

```bash
wasmtime --version
```

## First program

```wat
(module
  (func (export "run")))
```

## Project guidance

Select a source language, WASI/browser target, runtime, and capability model for the workload. Keep versions and dependencies project-local where practical.

## Official documentation

- [WebAssembly documentation](https://webassembly.org/)
- [Language catalog](README.md)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Author["Developer"]
    Source["Source files"]
    Topic["WebAssembly"]
    Deps["Project packages and tools"]
    Target["Program library or runtime"]
    Author -->|"writes"| Source
    Source -->|"uses"| Topic
    Topic -->|"combines with"| Deps
    Deps -->|"builds or runs"| Target
```
