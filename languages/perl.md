# Perl

> A mature scripting language used for text processing, automation, and existing systems.

## Set up on macOS

macOS may include a system Perl. Install a separately managed Perl for project work rather than replacing system files.

```bash
brew install perl
```

## Verify the toolchain

```bash
perl --version
```

## First program

```perl
use strict;
use warnings;
print "Hello, world!\n";
```

## Project guidance

Use `cpanm` or the project-standard dependency manager and pin module versions. Keep versions and dependencies project-local where practical.

## Official documentation

- [Perl documentation](https://perldoc.perl.org/)
- [Language catalog](README.md)
