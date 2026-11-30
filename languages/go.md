# Go

> A compiled language focused on simple deployment, concurrency, and cloud services.

## Set up on macOS

Homebrew provides the Go toolchain; use the official download page if you need a specific release.

```bash
brew install go
```

## Verify the toolchain

```bash
go version
```

## First program

```go
package main

import "fmt"

func main() {
    fmt.Println("Hello, world!")
}
```

## Project guidance

Use modules and commit `go.mod` and `go.sum`. Keep versions and dependencies project-local where practical.

## Official documentation

- [Go documentation](https://go.dev/doc/)
- [Language catalog](README.md)
