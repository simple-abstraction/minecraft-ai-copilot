# Blueprints

This is the only shared source of approved designs. A blueprint specifies what to build; a procedure explains how to carry out a category of work; a skill is executable code.

- **Markdown designs** describe adjustable geometry, materials, an anchor, facing and verification. The installer publishes these into the Unleashed knowledge pack automatically. Start with [starter house](starter-house.md), [fenced enclosure](fenced-enclosure.md) or [crop plot](crop-plot.md). The 5×5 house is deliberately small; 8×8 and 16×16 are supported parameters, not verified builds.
- **Captured JSON** describes a fixed-volume design with block IDs and properties relative to an anchor. It can be relocated and rotated by a suitable executor, but is not inherently resizable. Captured JSON is not a native Unleashed knowledge format.

With the optional scripting JAR installed, the installer generates a read-only registered blueprint tool from approved captured JSON files. It exposes metadata and bounded slices, not the entire file. Without scripting, captured designs remain human-readable only. The installer never copies approved designs into the private output workspace. The native tool integration is still awaiting live verification; neither format has a deterministic survival placement executor yet.

## Create and share a captured design

In a disposable creative Java world where you have permission, build an original structure. Use a Structure Block in Save mode (`/give @s minecraft:structure_block`), select its bounding box, exclude entities, and save to disk. Find the saved `.nbt` in the world save's generated structure directory. The anchor below is relative to the minimum corner of your selection, not a world coordinate.

From the repo root, run:
```powershell
python tools/capture_blueprint.py "C:/path/to/house.nbt" --id my-house --anchor 2 1 0 --facing north
```

The coordinates are examples; use the actual offsets and outward facing. The converter saves a new JSON draft in `output/global/blueprints/drafts/`. It does not run Minecraft, contact a model, or modify the world. It records palette properties, air/void and missing cells; entities and block-entity payloads (contents, sign text, etc.) are excluded. Review geometry, origin, air and terrain policy, material list and any omissions. Move the reviewed JSON into this folder, then run the installer again. A filename matching the JSON ID is required. Being in this folder is the approval decision; there is no second approved folder.

Share an original design file manually or commit it by agreement. Private drafts never appear in the shared catalog. A future native capture skill should use the same schema: selected bounds, anchor, facing, precise block states, missing-cell handling and no automatic promotion. Sandbox scripts cannot run Python directly, so native capture/export must be verified before shipping it.

[Structure Block reference](https://minecraft.wiki/w/Structure_Block) · [Java structure file format](https://minecraft.wiki/w/Structure_file)



## Sharing an approved blueprint

1. Create or capture an original design.
2. Review its dimensions, materials, anchor, orientation and block-state information.
3. Move the reviewed file into blueprints/.
4. Share the individual Markdown or JSON file, or submit it through GitHub.
5. The recipient places the file into their blueprints/ directory.
6. The recipient reruns the installer.

Blueprint sharing is independent of world sharing.
The recipient does not need the original creative world to use a properly captured design.

Do not automatically publish private drafts, world saves or designs belonging to other players without their permission.