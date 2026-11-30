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
