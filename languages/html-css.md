# HTML and CSS

> Web standards for document structure and presentation; they are not general-purpose programming languages.

## Set up on macOS

No compiler is required. Install a modern browser and editor; use a local development server when needed.

```bash
# No compiler is required; use a modern browser and editor.
```

## Verify the toolchain

```bash
node --version
```

## First program

```html
<!doctype html>
<html lang="en">
  <head><meta charset="utf-8"><title>Hello</title></head>
  <body><h1>Hello, world!</h1></body>
</html>
```

## Project guidance

Use semantic HTML, responsive CSS, and accessibility checks; add JavaScript only for behavior. Keep versions and dependencies project-local where practical.

## Official documentation

- [HTML and CSS documentation](https://developer.mozilla.org/docs/Learn)
- [Language catalog](README.md)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Author["Developer"]
    Source["Source files"]
    Topic["HTML and CSS"]
    Deps["Project packages and tools"]
    Target["Program library or runtime"]
    Author -->|"writes"| Source
    Source -->|"uses"| Topic
    Topic -->|"combines with"| Deps
    Deps -->|"builds or runs"| Target
```
