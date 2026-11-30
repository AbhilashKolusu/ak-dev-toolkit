# Godot

> Open-source game engine for 2D and 3D projects.

**Category:** [Game development index](README.md)

## When it fits

- An open-source engine and accessible 2D workflow are important.
- The team is comfortable with GDScript or the engine's supported language options.

## Trade-offs to evaluate

- Validate target-platform export templates and console deployment requirements.
- Prototype the rendering, asset, and performance needs of the actual game.
- Review long-term engine support and available production expertise.

## Start here

- [Godot documentation](https://docs.godotengine.org/en/stable/)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Player["Player input"]
    Topic["Godot"]
    Logic["Game systems"]
    Platform["Graphics audio and input"]
    Release["Target platform"]
    Player -->|"interacts with"| Topic
    Topic -->|"runs"| Logic
    Logic -->|"uses"| Platform
    Platform -->|"ships to"| Release
```
