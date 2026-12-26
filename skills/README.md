# Executable skills

Skills are reusable, programmatic capabilities that extend Mindcraft Unleashed. Unlike knowledge procedures, which guide the agent's decisions executable skills perform defined operations and can reduce unnecessary LLM inference.

## Integration

The optional Unleashed scripting add-on supports sandboxed JavaScript. The installer deploys supported skills to the native Mindcraft pack directory, where they can be registered as callable tools and discovered by the agent.

Skills execute locally. Selecting a skill or interpreting its results may still require model inference. Skills do not grant arbitrary shell, Python or filesystem access.

## Current implementation

- `blueprint-reader.js` — A template that the installer combines with approved captured blueprint data. It exposes a read-only tool for retrieving blueprint metadata and sections of a design. It does not construct buildings.

Registration and execution must be verified in-game.

## Future capabilities

- Blueprint construction and structure capture.
- Mining and resource deposit cycles.
- Agricultural and livestock maintenance.
- Landmark recording and spatial memory management.
- Human handoff and runtime control, where supported.

## Development principles

- Leverage existing Mindcraft tools before introducing custom implementations.
- Define inputs, expected outcomes, resource limits, stopping conditions and failure behavior.
- Verify execution and measurable results before sharing.
- Keep general gameplay strategy in the knowledge pack.
- Keep experimental and unreviewed skills local.

Custom skills should address demonstrated gameplay needs rather than duplicate existing functionality.

## Reference

[Unleashed scripting and skill API](https://docs.mindcraft-ce.com/unleashed/scripting/)