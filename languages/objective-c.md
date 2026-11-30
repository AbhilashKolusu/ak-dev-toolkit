# Objective-C

> An Apple-platform language used by existing Cocoa code and interoperability layers.

## Set up on macOS

Install Xcode or Apple's Command Line Tools for Clang and Apple SDK headers.

```bash
xcode-select --install
```

## Verify the toolchain

```bash
clang --version
```

## First program

```objectivec
#import <Foundation/Foundation.h>

int main(void) {
    @autoreleasepool {
        NSLog(@"Hello, world!");
    }
    return 0;
}
```

## Project guidance

Use ARC where appropriate and follow the conventions of the existing Apple project. Keep versions and dependencies project-local where practical.

## Official documentation

- [Objective-C documentation](https://developer.apple.com/documentation/objectivec)
- [Language catalog](README.md)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Author["Developer"]
    Source["Source files"]
    Topic["Objective-C"]
    Deps["Project packages and tools"]
    Target["Program library or runtime"]
    Author -->|"writes"| Source
    Source -->|"uses"| Topic
    Topic -->|"combines with"| Deps
    Deps -->|"builds or runs"| Target
```
