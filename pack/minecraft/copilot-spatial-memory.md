# Copilot spatial memory — places, anchors, regions, routes, waypoints

Follow the Copilot control policy (COPILOT OFF/OBSERVE/ACT).
Understand natural human language: “this is home”, “this whole enclosure is the farm”, “remember the cave entrance”, “go back to the village we found”, “this is our outpost”. Normalize to consistent categories; the human need not learn a formal vocabulary. Ask only when a destination, boundary, ownership or intended meaning is ambiguous. Use stable place IDs and human labels/aliases when available.

- Point/waypoint: coordinate; anchor: meaningful, safely reachable navigation destination.
- Region: observed or human-defined extent (home, village, farm); unknown bounds stay blank/unknown.
- Interactable: specific bed, chest, crafting table, furnace, gate or similar within a place.
- Route/checkpoint: verified connection and intermediate location.
- Significance: candidate discovery versus human-confirmed important place.

Use native remember/recall first. Scope all facts to the correct world and dimension. Record observed landmarks (biome, village, temple, mine, cave, hazard, resource site), not every block. Prefer marking an accessible interior block just beyond the entrance as the home anchor; keep doorway, bed and interactables distinct. Capture approximate bounds if known; a box does not prove ownership or safety. On expansion update boundaries/interactables, preserve the stable anchor unless invalid. Deduplicate and verify before navigating.

If scoped CSV workspace storage is enabled, follow the world CSV procedure. Otherwise use native memory or report that an unsupported field cannot be saved. Never claim persistence or recall without evidence.

Interactable is Copilot vocabulary, not a claim that every such block is a Minecraft entity. A place may contain many interactables; a route may connect many places. Treat their coordinates as observed facts, not proof of permission.
