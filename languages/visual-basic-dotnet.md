# Visual Basic .NET

> A .NET language used in existing business applications and selected desktop workloads.

## Set up on macOS

Install the .NET SDK using Microsoft's macOS instructions. Confirm that the project type is supported on macOS.

```bash
brew install --cask dotnet-sdk
```

## Verify the toolchain

```bash
dotnet --info
```

## First program

```vb
Module Program
    Sub Main()
        Console.WriteLine("Hello, world!")
    End Sub
End Module
```

## Project guidance

Check workload and project-type support; legacy Windows-only applications may need Windows. Keep versions and dependencies project-local where practical.

## Official documentation

- [Visual Basic .NET documentation](https://learn.microsoft.com/dotnet/visual-basic/)
- [Language catalog](README.md)
