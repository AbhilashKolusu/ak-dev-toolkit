# PHP

> A server-side language with a broad web application and CMS ecosystem.

## Set up on macOS

Install the Homebrew PHP package or follow the official macOS setup guidance.

```bash
brew install php
```

## Verify the toolchain

```bash
php --version
composer --version
```

## First program

```php
<?php
echo "Hello, world!\n";
```

## Project guidance

Use Composer and commit `composer.lock`. Keep versions and dependencies project-local where practical.

## Official documentation

- [PHP documentation](https://www.php.net/manual/en/)
- [Language catalog](README.md)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Author["Developer"]
    Source["Source files"]
    Topic["PHP"]
    Deps["Project packages and tools"]
    Target["Program library or runtime"]
    Author -->|"writes"| Source
    Source -->|"uses"| Topic
    Topic -->|"combines with"| Deps
    Deps -->|"builds or runs"| Target
```
