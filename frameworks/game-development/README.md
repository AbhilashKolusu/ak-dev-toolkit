# Game Development Engines

Compare engines by target platform, rendering needs, team experience, and licensing.

| Guide | Primary fit |
|---|---|
| [Godot](godot.md) | Open-source 2D and 3D game development |
| [Unity](unity.md) | Cross-platform games and interactive applications |
| [Unreal Engine](unreal-engine.md) | High-fidelity 3D production and real-time visualization |

Prototype one representative scene and test the full build, asset, profiling, and deployment workflow before committing to an engine.

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Player["Player input"]
    Topic["Game Development Engines"]
    Logic["Game systems"]
    Platform["Graphics audio and input"]
    Release["Target platform"]
    Player -->|"interacts with"| Topic
    Topic -->|"runs"| Logic
    Logic -->|"uses"| Platform
    Platform -->|"ships to"| Release
```
