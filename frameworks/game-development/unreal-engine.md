# Unreal Engine

> Real-time engine and editor for games, visualization, and interactive 3D applications.

**Category:** [Game development index](README.md)

## When it fits

- High-fidelity 3D rendering and Unreal's production ecosystem are central requirements.
- The team can support C++ or visual scripting workflows and the engine's build pipeline.

## Trade-offs to evaluate

- Check licensing, target-platform requirements, source-build needs, and hardware requirements.
- Profile representative scenes early; rendering capability does not remove optimization work.
- Validate asset pipeline, team skills, and release process before large-scale adoption.

## Start here

- [Unreal Engine documentation](https://dev.epicgames.com/documentation/en-us/unreal-engine)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Player["Player input"]
    Topic["Unreal Engine"]
    Logic["Game systems"]
    Platform["Graphics audio and input"]
    Release["Target platform"]
    Player -->|"interacts with"| Topic
    Topic -->|"runs"| Logic
    Logic -->|"uses"| Platform
    Platform -->|"ships to"| Release
```
