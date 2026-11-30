# Python

> General-purpose language widely used for automation, web services, AI, and data.

## Set up on macOS

Use a project-aware Python toolchain rather than modifying the macOS system Python. `uv` can manage interpreters and project environments.

```bash
brew install uv
uv python install
```

## Verify the toolchain

```bash
uv --version
```

## First program

```python
print("Hello, world!")
```

## Project guidance

Use `uv` or another project manager, a virtual environment, and a committed lockfile. Keep versions and dependencies project-local where practical.

## Official documentation

- [Python documentation](https://docs.python.org/3/)
- [Language catalog](README.md)
