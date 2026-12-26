// Template: the installer injects COPILOT_BLUEPRINTS as plain JSON data.
// This tool is deliberately read-only, with a bounded result for model context.
// 
// This is a source template, not a standalone Minecraft mod or manually executed script.
// The Python installer combines this reader with reviewed JSON blueprint data from blueprints/.
// The generated script is deployed as: <gameDir>/mindcraft/mods/minecraft/copilot-blueprints.js
// Unleashed's optional scripting add-on registers the reader as a discoverable agent tool.
// This tool is read-only. It does not place blocks, execute Python, access the repository filesystem, or change the Minecraft world.
// Returning small sections of a blueprint helps limit unnecessary model context.

pack.registerTool({
  name: "copilotBlueprint",
  description: "Read an approved captured Copilot blueprint by ID. offset=0, limit=0 returns metadata; limit=1..64 returns a slice of exact relative block states. No placement.",
  params: [
    { name: "id", type: "string" },
    { name: "offset", type: "integer" },
    { name: "limit", type: "integer" }
  ],
  action: false,
  timeoutMs: 5000
}, (args) => {
  if (!Object.prototype.hasOwnProperty.call(COPILOT_BLUEPRINTS, args.id)) {
    return JSON.stringify({ ok: false, error: "Unknown approved blueprint ID" });
  }
  const b = COPILOT_BLUEPRINTS[args.id];
  const start = args.offset;
  const limit = args.limit;
  if (!Number.isInteger(start) || start < 0 || !Number.isInteger(limit) || limit < 0 || limit > 64) {
    return JSON.stringify({ ok: false, error: "offset >= 0; limit 0..64" });
  }
  if (limit === 0) {
    return JSON.stringify({
      id: b.id, size: b.size, bounds_relative: b.bounds_relative,
      anchor_in_capture: b.anchor_in_capture, source_outward_facing: b.source_outward_facing,
      minecraft_data_version: b.minecraft_data_version, total: b.blocks.length,
      capture_summary: b.capture_summary, placement_policy: b.placement_policy
    });
  }
  if (start >= b.blocks.length) return JSON.stringify({ id: b.id, total: b.blocks.length, blocks: [], next: null });
  const blocks = b.blocks.slice(start, start + limit).map(record => ({
    at: record.at, ...b.palette[record.state]
  }));
  return JSON.stringify({
    id: b.id, total: b.blocks.length, offset: start,
    next: start + blocks.length < b.blocks.length ? start + blocks.length : null, blocks
  });
});
