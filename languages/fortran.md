# Fortran

> A compiled language with a long history in scientific and high-performance computing.

## Set up on macOS

Homebrew GCC includes `gfortran`; Apple Clang does not provide a Fortran compiler.

```bash
brew install gcc
```

## Verify the toolchain

```bash
gfortran --version
```

## First program

```fortran
program hello
  print *, "Hello, world!"
end program hello
```

## Project guidance

Use the compiler and numerical libraries supported by the target HPC environment. Keep versions and dependencies project-local where practical.

## Official documentation

- [Fortran documentation](https://fortran-lang.org/learn/)
- [Language catalog](README.md)
