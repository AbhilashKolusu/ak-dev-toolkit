# COBOL

> A business-oriented language still used in established transaction and financial systems.

## Set up on macOS

Use GNU COBOL or the compiler used by the target organization; confirm Homebrew formula availability for your macOS/CPU.

```bash
# Install GNU COBOL or the target vendor compiler using current macOS instructions.
```

## Verify the toolchain

```bash
cobc --version
```

## First program

```cobol
       IDENTIFICATION DIVISION.
       PROGRAM-ID. HELLO.
       PROCEDURE DIVISION.
           DISPLAY "Hello, world!".
           STOP RUN.
```

## Project guidance

Compiler dialects, encodings, and mainframe integration vary; use the target system toolchain. Keep versions and dependencies project-local where practical.

## Official documentation

- [COBOL documentation](https://gnucobol.sourceforge.io/)
- [Language catalog](README.md)
