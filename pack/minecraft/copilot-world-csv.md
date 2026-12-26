# Copilot world memory — scoped workspace, memory.md and places.csv

Follow the Copilot control policy.
Use only if the human enabled the scoped Unleashed workspace. Discover the native `workspace` tool with `findTools` if it is not already exposed. Inspect its current parameters and use its supported open/list/read/write operations; do not invent arguments or use shell, Python, HTTP, or arbitrary filesystem access. If not available, report that file-backed memory is unavailable and use native remember/recall. Do not retry discovery on every turn.

Select the current server/world scope, not global scope. Mindcraft creates a per-server/save-name space and a `memory.md` file; its first access in a session may return that file automatically. Confirm the active world identity, dimension and scope before access. A matching name alone does not prove it is the same save. Use a human-confirmed unique world ID (a unique save name confirmed by the player is sufficient); ask if ambiguous or if records disagree. Do not share coordinates across worlds.

## Strategic context — memory.md

Maintain one short `## Copilot world context` section in that world's existing `memory.md`, preserving unrelated content. Use at most 10 short bullets and approximately 250 words; omit unknown details or mark them unknown. Suggested fields:

- World ID and progression (new, established or uncertain; current development stage).
- Confirmed home, spawn/outpost and respawn status (reference place IDs where available).
- Approved exploration bounds, ownership and standing world-specific constraints.
- Current priorities, relevant infrastructure or supply constraints.
- Last verified checkpoint, interrupted objective or outstanding human decision, if relevant.

Read the summary once on authorized orientation or re-engagement, then reuse it while current. Refresh when a relevant verified fact changes (home, boundaries, progression, checkpoint, priorities or a human correction); do not append a diary, duplicate coordinates, copy the CSV or rewrite unchanged facts. Update only the Copilot section, verify the write, and preserve other notes. A remembered goal is context, not authority to act or resume. Do not store secrets, control-state claims, speculative facts or universal strategies here.

## Spatial records — places.csv

Authoritative CSV for this copilot's extended places: places.csv in the current world workspace. UTF-8, one header, standard comma-delimited CSV with quoted values as needed, one current record per stable place_id. Exact header:

world_id,place_id,kind,label,dimension,x,y,z,min_x,min_y,min_z,max_x,max_y,max_z,parent_id,importance,ownership,status,source,last_verified,notes

Required: world_id, place_id, kind, label, dimension, x,y,z, importance, status, source. Coordinates are integer block coordinates; bounds are optional inclusive 3D boxes; parent_id is optional; last_verified is an ISO-8601 UTC timestamp if available. Unknown optional fields stay blank. Kinds include home, outpost, village, spawn, mine, cave, farm, biome, temple, hazard, interactable, waypoint. Importance candidate or confirmed; status active, unverified, stale or removed; source human or observed. Do not invent evidence or timestamps.

Read on authorized orientation/re-engagement, before navigation to an uncertain place and before any write. If absent, report it during read-only orientation; create the header only for an authorized record write. Use cached verified rows when current; do not reread an unchanged table for every tool action. Reuse IDs for known places; match world/dimension/kind/label and nearby coordinates, verify before merging. Add only meaningful discoveries or human-designated sites. Update an existing row for verified changed bounds/coordinates/status; never blindly append duplicate rows. Preserve unrelated rows, quote notes/labels correctly, verify the result after write. Do not overwrite another world's data; if conflicting/oversized/unreadable, stop and ask. CSV is not a concurrent database; assume one writer and keep backups.

Use local observation events for future automatic updates; do not request inference for each block or tick. In OFF no new reads/writes/observations; in OBSERVE only an implemented local observer may update without model calls, or the human may explicitly authorize a read-only query where supported. In ACT read/write via available workspace tools as needed for the authorized objective. A read-only orientation must not create or modify either file; ask before changing world context outside an authorized task. Share only a compact relevant subset with reasoning, never the full history on every call. No automatic collector is implied by this document.

Do not write blueprints or knowledge into the world places table. The approved design library is independent of private workspace data.
