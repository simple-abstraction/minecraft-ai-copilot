# AI Copilot for Minecraft

The Minecraft AI Copilot is a local-first project that enables a player to delegate control to an observable AI-assisted collaborator. It builds on [Mindcraft Unleashed](https://docs.mindcraft-ce.com/unleashed/), a client-side mod that connects an LLM to Minecraft's game state and actions.

The goal is to make routine gameplay more manageable while expanding what players can accomplish in their worlds. By combining spatial awareness, persistent world memory, strategic reasoning and reusable procedures, the project aims to develop an intelligent collaborator that can gather resources, construct buildings, maintain settlements, explore unfamiliar terrain and work toward increasingly complex objectives. Rather than replacing the player, the Copilot is designed to support a dynamic partnership in which humans guide strategy, contribute creativity and delegate labor-intensive tasks. Over time, the vision is for an agent that develops a deeper understanding of each world, learns from experience and becomes an increasingly capable companion while minimizing unnecessary model inference and keeping the player in control of critical decisions. 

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

## Playing with Copilot

Open the Mindcraft dashboard at http://127.0.0.1:8081 while playing Minecraft. Use the main message box to communicate with your Copilot in natural language.

### Control states

| Command | What it means |
| --- | --- |
| COPILOT OFF | Stop working and return control to the player. |
| COPILOT OBSERVE | Watch while the player takes control. |
| COPILOT ACT | Independently carry out the player's instructions. |
| COPILOT AUTO | Autonomous gameplay (planned, not yet supported). |

Control states are experimental. If the agent continues acting after a handoff, use the dashboard's Stop control. Closing Minecraft stops the local agent.

### Giving instructions

Start with small, achievable objectives. You do not need to memorize special commands or understand the knowledge pack.

- "COPILOT ACT. Look around and tell me what you find."
- "Gather 16 oak logs without damaging any buildings."
- "Remember this location as our home."
- "Return home and deposit your resources."
- "Stop working and wait for further instructions."

Tell the Copilot what matters in your world, including important locations, protected buildings, exploration boundaries and priorities. Persistent world memory requires the optional workspace configuration.

The Copilot may ask questions, encounter obstacles or need your assistance. Give it feedback and take over whenever necessary.

Start in a backed-up singleplayer world. Keep objectives manageable and monitor model usage, especially when leaving the agent running.

## Development direction

- Player-controlled handoff between manual play and agent-assisted tasks.
- Persistent world knowledge and reusable gameplay procedures.
- More reliable construction, resource gathering and settlement development.
- Efficient model usage and, eventually, interchangeable model providers.

This is an experimental project. The installer and knowledge-guided world orientation have been exercised in a local world. Fully enforced control states, automated CSV collection, blueprint construction and unattended autonomy remain development goals.

Built independently on Mindcraft Unleashed; not directly affiliated with Mojang or the Mindcraft project.
