# Ruby

> A dynamic language used for web applications, automation, and developer tooling.

## Set up on macOS

Avoid changing Apple's system Ruby. Use Homebrew or a Ruby version manager for project runtimes.

```bash
brew install ruby
```

## Verify the toolchain

```bash
ruby --version
gem --version
```

## First program

```ruby
puts "Hello, world!"
```

## Project guidance

Use Bundler and commit `Gemfile.lock` for applications. Keep versions and dependencies project-local where practical.

## Official documentation

- [Ruby documentation](https://www.ruby-lang.org/en/documentation/)
- [Language catalog](README.md)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Author["Developer"]
    Source["Source files"]
    Topic["Ruby"]
    Deps["Project packages and tools"]
    Target["Program library or runtime"]
    Author -->|"writes"| Source
    Source -->|"uses"| Topic
    Topic -->|"combines with"| Deps
    Deps -->|"builds or runs"| Target
```
