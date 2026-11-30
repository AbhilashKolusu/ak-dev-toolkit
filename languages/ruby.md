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
