# Rust

> A systems language emphasizing memory safety, performance, and explicit ownership.

## Set up on macOS

The recommended toolchain manager is rustup. Review its official installation instructions before installing.

```bash
curl --proto "=https" --tlsv1.2 -sSf https://sh.rustup.rs | sh
```

## Verify the toolchain

```bash
rustc --version
cargo --version
```

## First program

```rust
fn main() {
    println!("Hello, world!");
}
```

## Project guidance

Use Cargo, commit `Cargo.lock` for applications, and run `cargo fmt` and Clippy. Keep versions and dependencies project-local where practical.

## Official documentation

- [Rust documentation](https://doc.rust-lang.org/book/)
- [Language catalog](README.md)
