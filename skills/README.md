# Executable skills

A skill is code that performs a defined operation. It's different from the Markdown mining procedure already in the knowledge pack: a procedure tells the agent what to prioritize, while a skill can actually run a bounded series of game operations.

The optional Unleashed scripting add-on exposes sandboxed JavaScript tools. The installer places reviewed `copilot-*.js` skills in the native pack directory. Unleashed registers them at load time; the Brain/Task discovers them by tool description (for example with `findTools`) and invokes them rather than reading this README. No arbitrary shell or Python execution is granted.

[`blueprint-reader.js`](../blueprints/blueprint-reader.js) is a template, not a standalone pack script. The installer combines it with approved captured-blueprint data to create a read-only tool in the installed pack. It returns metadata or small slices on request. It doesn't place blocks. Scripting must be installed and the registration must be verified in-game.

Future skills might complete a bounded mining-and-deposit cycle, place a wall segment, scan a selected creative structure, or record a landmark without needing a model to reason about every step. Add implementations only after the tool contract, stop conditions and actual results can be verified. Keep general strategy in the knowledge pack and avoid independently duplicating it here.

[Unleashed script and skill API](https://docs.mindcraft-ce.com/unleashed/scripting/)


## Relationship to knowledge procedures

Knowledge procedures establish behavioral strategy.
Executable skills implement reusable operations.

The agent can use mining, farming, resource banking and other written procedures without any custom executable skills.

First test Mindcraft's existing tools and determine which gameplay problems require additional automation.

Future custom skills should preferentially orchestrate existing native Mindcraft tools rather than duplicate their functionality.

A reviewed skill should define its inputs, expected result, resource limits, safety conditions, stopping conditions and failure behavior.

Save experimental agent-generated skills locally.
Only reviewed and deliberately approved implementations should be added to the shared skills library.