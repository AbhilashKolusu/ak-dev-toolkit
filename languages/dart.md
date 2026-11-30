# Dart

> A client-optimized language used primarily with Flutter for cross-platform applications.

## Set up on macOS

Install Flutter from its official macOS guide; the Flutter SDK includes the Dart toolchain.

```bash
brew install --cask flutter
```

## Verify the toolchain

```bash
flutter --version
dart --version
```

## First program

```dart
void main() {
  print("Hello, world!");
}
```

## Project guidance

Use `pubspec.yaml` and the lockfile; test native plugins on each target platform. Keep versions and dependencies project-local where practical.

## Official documentation

- [Dart documentation](https://dart.dev/guides)
- [Language catalog](README.md)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Author["Developer"]
    Source["Source files"]
    Topic["Dart"]
    Deps["Project packages and tools"]
    Target["Program library or runtime"]
    Author -->|"writes"| Source
    Source -->|"uses"| Topic
    Topic -->|"combines with"| Deps
    Deps -->|"builds or runs"| Target
```
