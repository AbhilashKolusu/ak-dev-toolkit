# Haskell

> A statically typed functional language used in research, compilers, and production services.

## Set up on macOS

GHCup is the common toolchain manager. Follow its current official macOS instructions to install GHC and Cabal.

```bash
# Install GHCup using the current official macOS guide
```

## Verify the toolchain

```bash
ghc --version
cabal --version
```

## First program

```haskell
main :: IO ()
main = putStrLn "Hello, world!"
```

## Project guidance

Use Cabal or Stack according to the project and pin compiler versions. Keep versions and dependencies project-local where practical.

## Official documentation

- [Haskell documentation](https://www.haskell.org/documentation/)
- [Language catalog](README.md)
