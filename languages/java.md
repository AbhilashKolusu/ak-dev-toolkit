# Java

> A general-purpose JVM language with a broad enterprise and application ecosystem.

## Set up on macOS

Install a supported JDK distribution. Use a Java version manager when projects require different JDK releases.

```bash
brew install --cask temurin
```

## Verify the toolchain

```bash
java --version
javac --version
```

## First program

```java
class Hello {
    public static void main(String[] args) {
        System.out.println("Hello, world!");
    }
}
```

## Project guidance

Use Maven or Gradle with a wrapper committed to the repository. Keep versions and dependencies project-local where practical.

## Official documentation

- [Java documentation](https://dev.java/learn/)
- [Language catalog](README.md)
