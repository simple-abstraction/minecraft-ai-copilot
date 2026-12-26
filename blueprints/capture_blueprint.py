# HUMAN WORKFLOW
#
# 1. Build an original structure in a creative world.
# 2. Save the selected volume using a Minecraft Structure Block.
# 3. Locate the resulting .nbt file inside the world save.
# 4. Run this converter locally from the repository.
# 5. Review the JSON draft in:
#    output/global/blueprints/drafts/
# 6. Move the reviewed design into blueprints/.
# 7. Rerun the Copilot installer.
#
# This utility does not require an LLM or API credentials.
# It does not modify the Minecraft world.


"""Convert a Java Edition Structure Block .nbt capture into a private draft.

No AI calls, external dependencies, game writes, or automatic publishing.
The result preserves block IDs/properties, but deliberately omits block-entity
contents and entities. It is a design capture, not an Unleashed build command.
"""
import argparse
import collections
import gzip
import io
import json
from pathlib import Path
import re
import struct

MAX_BYTES = 32 * 1024 * 1024
MAX_LIST = 1_000_000
MAX_CELLS = 1_000_000
ID = re.compile(r"[a-z0-9][a-z0-9_-]{0,63}\Z")


class Reader:
    """Bounded Java NBT reader; keep only data needed for the export."""
    def __init__(self, data):
        self.f = io.BytesIO(data)

    def read(self, n):
        data = self.f.read(n)
        if len(data) != n:
            raise ValueError("Truncated NBT file")
        return data

    def num(self, fmt):
        return struct.unpack(">" + fmt, self.read(struct.calcsize(">" + fmt)))[0]

    def string(self):
        # Structure palette names/properties and keys use normal ASCII/UTF-8.
        # Nonstandard Java modified UTF-8 in ignored entity data is not exported.
        return self.read(self.num("H")).decode("utf-8", errors="replace")

    def count(self):
        n = self.num("i")
        if not 0 <= n <= MAX_LIST:
            raise ValueError("NBT array/list size outside supported range")
        return n

    def tag(self, t, depth=0):
        if depth > 64:
            raise ValueError("NBT nesting exceeds limit")
        if t in (1, 2, 3, 4, 5, 6):
            return self.num({1:"b", 2:"h", 3:"i", 4:"q", 5:"f", 6:"d"}[t])
        if t in (7, 11, 12):
            return self.read(self.count() * {7:1, 11:4, 12:8}[t])
        if t == 8:
            return self.string()
        if t == 9:
            kind, n = self.num("B"), self.count()
            if n and kind == 0:
                raise ValueError("Invalid NBT list")
            return [self.tag(kind, depth + 1) for _ in range(n)]
        if t == 10:
            result = {}
            while True:
                kind = self.num("B")
                if kind == 0:
                    return result
                name = self.string()
                if name in result:
                    raise ValueError("Duplicate NBT compound key")
                result[name] = self.tag(kind, depth + 1)
        raise ValueError(f"Unsupported NBT tag {t}")

    def root(self):
        if self.num("B") != 10:
            raise ValueError("Expected a named Java NBT compound")
        self.string()
        result = self.tag(10)
        if self.f.read(1):
            raise ValueError("Unexpected bytes after NBT root")
        return result


def load_structure(path):
    with path.open("rb") as raw:
        magic = raw.read(2)
        raw.seek(0)
        if magic == b"\x1f\x8b":
            with gzip.GzipFile(fileobj=raw) as stream:
                data = stream.read(MAX_BYTES + 1)
        else:
            data = raw.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError("NBT file exceeds decompressed size limit")
    return Reader(data).root()


def triple(v, label):
    if not isinstance(v, (list, tuple)) or len(v) != 3 or any(type(x) is not int for x in v):
        raise ValueError(f"Expected three integer {label} values")
    return tuple(v)


def convert(nbt, name, anchor, facing):
    size = triple(nbt.get("size"), "size")
    if any(n < 1 for n in size) or size[0] * size[1] * size[2] > MAX_CELLS:
        raise ValueError("Unsupported capture size")
    if any(not 0 <= a < n for a, n in zip(anchor, size)):
        raise ValueError("Anchor must be inside the selected structure, relative to its minimum corner")
    if "palettes" in nbt:
        raise ValueError("Multiple alternative palettes are not supported; save a normal single-palette Structure Block capture")
    raw_palette = nbt.get("palette")
    if not isinstance(raw_palette, list) or not raw_palette:
        raise ValueError("Structure has no block-state palette")
    palette = []
    for entry in raw_palette:
        if not isinstance(entry, dict):
            raise ValueError("Invalid palette entry")
        block = entry.get("Name")
        props = entry.get("Properties", {})
        if not isinstance(block, str) or not re.fullmatch(r"[a-z0-9_.-]+:[a-z0-9_./-]+", block):
            raise ValueError("Invalid block ID in palette")
        if not isinstance(props, dict) or any(not isinstance(k, str) or not isinstance(v, str) for k, v in props.items()):
            raise ValueError("Invalid block-state properties")
        palette.append({"block": block, "properties": props})
    raw_blocks = nbt.get("blocks")
    if not isinstance(raw_blocks, list):
        raise ValueError("Structure has no blocks list")
    records, seen = [], set()
    counts = collections.Counter()
    air = void = nbt_omitted = 0
    for block in raw_blocks:
        if not isinstance(block, dict):
            raise ValueError("Invalid block record")
        pos = triple(block.get("pos"), "position")
        state = block.get("state")
        if any(not 0 <= p < n for p, n in zip(pos, size)) or pos in seen:
            raise ValueError("Out-of-bounds or duplicate block position")
        if type(state) is not int or not 0 <= state < len(palette):
            raise ValueError("Invalid block palette index")
        seen.add(pos)
        kind = palette[state]["block"]
        nbt_omitted += int("nbt" in block)
        rel = [p - a for p, a in zip(pos, anchor)]
        records.append({"at": rel, "state": state})
        if kind in ("minecraft:air", "minecraft:cave_air", "minecraft:void_air"):
            air += 1
        elif kind == "minecraft:structure_void":
            void += 1
        else:
            counts[kind] += 1
    entities = nbt.get("entities", [])
    if not isinstance(entities, list):
        raise ValueError("Invalid entities list")
    return {
        "schema": "copilot-captured-blueprint-v1",
        "id": name,
        "minecraft_data_version": nbt.get("DataVersion"),
        "size": list(size),
        "anchor_in_capture": list(anchor),
        "source_outward_facing": facing,
        "bounds_relative": {"min": [-a for a in anchor], "max": [n - 1 - a for n, a in zip(size, anchor)]},
        "palette": palette,
        "blocks": sorted(records, key=lambda b: (b["at"][1], b["at"][2], b["at"][0])),
        "capture_summary": {
            "recorded_cells": len(records),
            "unrecorded_cells": size[0]*size[1]*size[2] - len(records),
            "air_cells": air, "structure_void_cells": void,
            "omitted_block_entity_payloads": nbt_omitted,
            "omitted_entities": len(entities),
            "block_counts_not_item_requirements": dict(sorted(counts.items())),
        },
        "placement_policy": {
            "air": "do_not_clear_without_explicit_approval",
            "structure_void_or_missing_cell": "preserve",
            "terrain": "inspect_and_approve_excavation_foundation_and_supports",
            "rotation": "rotate_positions_and_directional_states_from_source_facing",
        },
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("structure", type=Path, help="Saved Java Structure Block .nbt file")
    p.add_argument("--id", required=True, help="Lowercase blueprint identifier")
    p.add_argument("--anchor", type=int, nargs=3, required=True, metavar=("X","Y","Z"), help="Door/anchor offset from selection minimum corner")
    p.add_argument("--facing", choices=("north", "east", "south", "west"), required=True, help="Source door's outward facing")
    args = p.parse_args()
    try:
        if not ID.fullmatch(args.id):
            raise ValueError("ID must be lowercase letters, digits, hyphens or underscores")
        if args.structure.suffix.lower() != ".nbt":
            raise ValueError("Choose a Java Structure Block .nbt capture")
        result = convert(load_structure(args.structure), args.id, tuple(args.anchor), args.facing)
        drafts = Path(__file__).resolve().parents[1] / "output" / "global" / "blueprints" / "drafts"
        drafts.mkdir(parents=True, exist_ok=True)
        target = drafts / (args.id + ".json")
        # No overwrites or implicit promotion: review the draft before sharing.
        payload = json.dumps(result, separators=(",", ":"), ensure_ascii=False) + "\n"
        with target.open("x", encoding="utf-8") as stream:
            stream.write(payload)
        print(f"Saved private draft: {target}")
        print(json.dumps(result["capture_summary"], indent=2))
        print("Review before moving into blueprints/. No world changes or API calls were performed.")
    except (OSError, ValueError, TypeError, struct.error, RecursionError) as exc:
        p.exit(1, f"Capture failed: {exc}\n")


if __name__ == "__main__":
    main()



# regarding relative coordinates
# Convert captured positions into offsets from the selected anchor, such as the lower front-door block.
# This allows the same blueprint to be positioned elsewhere without retaining its original world location.


# regarding omitted entity handling
# Do not include entity or block-entity payloads.
# These may contain inventories, signs, custom data or other information not required for block geometry.