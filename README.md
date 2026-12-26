# AI Copilot for Minecraft

The Minecraft AI Copilot is a local-first project that enables a player to delegate control to an observable AI-assisted collaborator. It builds on [Mindcraft Unleashed](https://docs.mindcraft-ce.com/unleashed/), a client-side mod that connects an LLM to Minecraft's game state and actions.

The goal is to make routine gameplay more manageable while keeping the player in control, developing an agent that can follow reusable procedures, remember locations across sessions, and work toward increasingly complex objectives.

## Project structure

- [Installation](installation/README.md): dependency setup, configuration and deployment.
- [Knowledge pack](pack/minecraft/README.md): gameplay strategies, world orientation, safety, resource management and human handoff.
- [Blueprints](blueprints/README.md): reusable building designs and a local structure converter.
- [Skills](skills/README.md): reusable agent capabilities implemented through Mindcraft's scripting system.
- [Version profiles](versions/): Minecraft, Fabric and mod dependency definitions.
- `output/`: optional private runtime workspace for world-specific data and generated artifacts.
- `backups/`: local backups of installer-managed files.

## Getting started

Follow the [installation guide](installation/README.md) to prepare a dedicated Minecraft Java instance, install the knowledge pack and connect an AI provider.

## Development direction

- Player-controlled handoff between manual play and agent-assisted tasks.
- Persistent world knowledge and reusable gameplay procedures.
- More reliable construction, resource gathering and settlement development.
- Efficient model usage and, eventually, interchangeable model providers.

This is an experimental project. The installer and knowledge-guided world orientation have been exercised in a local world. Fully enforced control states, automated CSV collection, blueprint construction and unattended autonomy remain development goals.

Built independently on Mindcraft Unleashed; not directly affiliated with Mojang or the Mindcraft project.
