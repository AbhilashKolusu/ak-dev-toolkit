# Unity

> Cross-platform real-time engine for games and interactive applications.

**Category:** [Game development index](README.md)

## When it fits

- The project benefits from Unity's editor, asset ecosystem, and target-platform coverage.
- C# and the available production tooling fit the team.

## Trade-offs to evaluate

- Confirm current licensing terms, platform support, and package compatibility.
- Profile representative scenes on target hardware and plan asset build pipelines.
- Establish version-control practices for scenes, binary assets, and generated files.

## Start here

- [Unity Manual](https://docs.unity3d.com/Manual/index.html)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Player["Player input"]
    Topic["Unity"]
    Logic["Game systems"]
    Platform["Graphics audio and input"]
    Release["Target platform"]
    Player -->|"interacts with"| Topic
    Topic -->|"runs"| Logic
    Logic -->|"uses"| Platform
    Platform -->|"ships to"| Release
```
