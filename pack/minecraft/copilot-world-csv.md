# Copilot world CSV memory — places.csv read, upsert and recall

Follow the Copilot control policy (COPILOT OFF/OBSERVE/ACT).
Use only if the human enabled the scoped Unleashed workspace. Use the current server/world scope, never global scope for world coordinates. Native workspace uses a per-server/save-name directory; confirm the human's unique world identifier, dimension and folder before access. Never assume matching world names are the same save. Use native memory if workspace is absent; never invent filesystem access.

Authoritative CSV for this copilot's extended places: places.csv in the current world workspace. UTF-8, one header, standard comma-delimited CSV with quoted values as needed, one current record per stable place_id. Exact header:

world_id,place_id,kind,label,dimension,x,y,z,min_x,min_y,min_z,max_x,max_y,max_z,parent_id,importance,ownership,status,source,last_verified,notes

Required: world_id, place_id, kind, label, dimension, x,y,z, importance, status, source. Coordinates are integer block coordinates; bounds are optional inclusive 3D boxes; parent_id is optional; last_verified is an ISO-8601 UTC timestamp if available. Unknown optional fields stay blank. Kinds include home, outpost, village, spawn, mine, cave, farm, biome, temple, hazard, interactable, waypoint. Importance candidate or confirmed; status active, unverified, stale or removed; source human or observed. Do not invent evidence or timestamps.

Read on authorized orientation/re-engagement, before navigation to an uncertain place and before any write. Create the header if absent. Reuse IDs for known places; match world/dimension/kind/label and nearby coordinates, verify before merging. Add only meaningful discoveries or human-designated sites. Update an existing row for verified changed bounds/coordinates/status; never blindly append duplicate rows. Preserve unrelated rows, quote notes/labels correctly, verify the result after write. Do not overwrite another world's data; if conflicting/oversized/unreadable, stop and ask. CSV is not a concurrent database; assume one writer and keep backups.

Use local observation events for future automatic updates; do not request inference for each block or tick. In OFF no reads/writes/observations; in OBSERVE only an implemented local observer may update without model calls. In ACT read/write via available workspace tools as needed. Share only a compact relevant subset with reasoning, never the full history on every call. No automatic collector is implied by this document.

Do not write blueprints or knowledge into the world places table. The approved design library is independent of private workspace data.
