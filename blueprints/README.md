# Blueprints

This folder is the canonical, shareable library of approved structures. Blueprints describe repeatable designs rather than requiring the agent to invent a structure from scratch every time.

- Markdown designs describe adjustable layouts, material requirements and placement guidance. The installer includes them in the Minecraft knowledge pack. A design may allow a player to specify dimensions, subject to its constraints.
- Captured JSON designs describe fixed block layouts and orientations. Changing dimensions of a fixed capture requires a new capture or an explicitly implemented transformation; arbitrary resizing is not assumed.

With the scripting add-on and approved captured JSON files, the installer generates a blueprint catalog and a read-only registered blueprint reader from the local [blueprint reader template](blueprint-reader.js). The agent can discover the reader using Mindcraft's tool discovery mechanisms and request bounded slices of a design. Reading a blueprint is not the same as reliably placing it in the world. Automated construction has not yet been verified.

## Capture a custom structure

Build and review the structure, preferably in a dedicated creative world.

1. Obtain a structure block in a world where commands are permitted: `/give @s minecraft:structure_block`.
2. Use the structure block's Save mode. Choose a unique name and namespace and define bounds that include the entire intended design. Exclude entities unless required for your manual work; the converter does not reproduce them.
3. Save the structure. Locate its `.nbt` file under the world save's generated structure directory (typically `generated/<namespace>/structure/`, or `structures/` in some versions). Verify that this is the correct structure before proceeding.
4. Run the local converter from the repository root, replacing the example source path with your saved file:

   ```powershell
   py blueprints/capture_blueprint.py "C:/path/to/house.nbt" --id my-house --anchor 2 1 0 --facing north
   ```

The anchor is relative to the minimum corner of the captured selection, not an absolute world coordinate. Choose a meaningful reference such as the entrance, and specify the intended facing. The converter records block palette IDs, properties and placement positions, including meaningful distinctions between air, structure void and missing positions. Entities and block-entity payloads are not reproduced. This is a deterministic local conversion, not a model request. The converter does not change the Minecraft world.

## Review and approve

The generated draft is written to `output/global/blueprints/drafts/`. Inspect the design, its dimensions, anchor, orientation, materials and terrain assumptions. In particular, check blocks with directional properties, open spaces, and whether a hillside design needs excavation or a flat footprint.

When satisfied, manually move or copy the JSON into this `blueprints/` folder. Its filename stem must match the blueprint ID. Rerun the installer to publish it to the agent's knowledge and scripted reader.

This folder is the single source of approved blueprints. There is no separate approved directory under `output/`.

## Share a design

Share the reviewed Markdown or JSON file, not the entire world save or private output workspace. A recipient can add it to their own blueprint folder and reinstall. Include any dependency or terrain requirements. World saves, if desired, should be shared separately.

A future native capture capability could use the same JSON schema and allow the agent to capture a selected structure directly in-game. That integration is not required for the manual capture workflow. The Python converter is not presently an agent-callable script; the Mindcraft JavaScript sandbox does not imply permission to execute arbitrary local shell commands.
