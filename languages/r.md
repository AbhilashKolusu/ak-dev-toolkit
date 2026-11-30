# R

> A language and environment for statistical computing, visualization, and research.

## Set up on macOS

Install the CRAN macOS build. RStudio is an optional IDE, not a requirement.

```bash
brew install --cask r
```

## Verify the toolchain

```bash
R --version
```

## First program

```r
cat("Hello, world!\n")
```

## Project guidance

Use project-local package libraries and record dependencies for reproducibility. Keep versions and dependencies project-local where practical.

## Official documentation

- [R documentation](https://cran.r-project.org/manuals.html)
- [Language catalog](README.md)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Author["Developer"]
    Source["Source files"]
    Topic["R"]
    Deps["Project packages and tools"]
    Target["Program library or runtime"]
    Author -->|"writes"| Source
    Source -->|"uses"| Topic
    Topic -->|"combines with"| Deps
    Deps -->|"builds or runs"| Target
```
