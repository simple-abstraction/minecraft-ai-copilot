# Minecraft knowledge pack

The Copilot knowledge pack provides strategies and operating expectations for Mindcraft Unleashed. The installer copies the `copilot-*.md` files to the active Minecraft installation's Mindcraft pack directory, where the agent can retrieve relevant instructions with Mindcraft's knowledge tool.

This README is a human-facing index. The installer deliberately does not include it in the runtime pack.

| File | Purpose |
| --- | --- |
| [Control](copilot-00-control.md) | Human ownership, OFF / OBSERVE / ACT / AUTO modes and handoff safeguards. |
| [World orientation](copilot-world-orientation.md) | Determine whether a world is new, established or uncertain; inspect before acting. |
| [Spatial memory](copilot-spatial-memory.md) | Meaningful locations, areas, ownership, interactables and navigation. |
| [World memory](copilot-world-csv.md) | Workspace discovery, compact strategic context in memory.md and structured place records in places.csv. |
| [Startup and respawn](copilot-startup-and-respawn-planning.md) | Early progression, respawn locations and preparation. |
| [Exploration and handoff](copilot-exploration-and-handoff.md) | Bounded exploration and decisions requiring player assistance. |
| [Task execution](copilot-task-execution-policy.md) | Scope, progress, failure handling and efficient task completion. |
| [Structures and shelter](copilot-structures-and-shelter.md) | Appropriate shelter and structure complexity. |
| [Building and blueprints](copilot-building-and-blueprints.md) | Use approved designs and adapt construction to the site. |
| [Settlement and village](copilot-settlement-and-village.md) | Establish and improve a settlement while respecting inhabitants. |
| [Wood gathering](copilot-wood-and-tree-gathering.md) | Identify trees, harvest responsibly and collect drops. |
| [Mining](copilot-mining-procedures.md) | Cave exploration, mine shafts, resource gathering and return routes. |
| [Farming](copilot-farming-procedures.md) | Crop, animal and other farming procedures. |
| [Resource banking](copilot-resource-banking.md) | Preserve valuables and organize storage. |
| [Death and recovery](copilot-death-and-recovery.md) | Death checkpoints, threat assessment and safe recovery. |

These files describe behavior and procedures; they do not themselves register new game actions, enforce runtime states or automatically write data. Make changes here first, then deploy with the [installer](../../installation/README.md). Avoid duplicating agent instructions in human documentation.
