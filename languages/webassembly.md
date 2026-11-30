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
