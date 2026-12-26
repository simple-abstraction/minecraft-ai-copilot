"""Validate and deploy Copilot into an existing, dedicated Minecraft Fabric instance.

No downloads, model calls, Minecraft launch, secret copying, or arbitrary shell execution.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import sys
import tempfile
import uuid
import zipfile

# Repository root, resolved relative to this script.
# This allows the installer to locate setup.local.json, version profiles, and knowledge files without relying on a computer-specific absolute repository path.

ROOT = Path(__file__).resolve().parents[1]
ID = re.compile(r"[a-z0-9][a-z0-9_-]{0,63}\Z")
MANAGED = re.compile(r"copilot-[a-z0-9_-]+[.](?:md|js)\Z")
MAX_BLUEPRINT_BYTES = 4 * 1024 * 1024


def read_json(path):
    with path.open(encoding="utf-8-sig") as stream:
        return json.load(stream)


def json_bytes(value):
    return (json.dumps(value, indent=2, ensure_ascii=False) + "\n").encode("utf-8")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def file_sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest() if hasattr(hashlib, "file_digest") else sha(stream.read())


def version(value):
    match = re.match(r"^(\d+)\.(\d+)\.(\d+)(?:$|[+.-])", str(value))
    if not match:
        raise ValueError(f"Expected a three-part version, got {value!r}")
    return tuple(map(int, match.groups()))


def absolute_path(setting, label):
    path = Path(os.path.expandvars(os.path.expanduser(setting)))
    if not path.is_absolute():
        raise ValueError(f"{label} must be an absolute path")
    return path.resolve()


def atomic_write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as temp:
        name = temp.name
        temp.write(data)
    try:
        os.replace(name, path)
    finally:
        if os.path.exists(name):
            os.unlink(name)


def safe_child(root, path):
    """Reject symlinks/junctions escaping the requested instance."""
    if not path.resolve().is_relative_to(root.resolve()):
        raise ValueError(f"Refusing path outside selected directory: {path}")
    if path.is_symlink():
        raise ValueError(f"Refusing symlink: {path}")
    return path


def jar_meta(path):
    try:
        with zipfile.ZipFile(path) as jar:
            info = jar.getinfo("fabric.mod.json")
            if info.file_size > 1024 * 1024:
                raise ValueError("fabric.mod.json too large")
            meta = json.loads(jar.read(info))
        if not isinstance(meta.get("id"), str) or not isinstance(meta.get("version"), str):
            raise ValueError("missing mod ID/version")
        return meta["id"], meta["version"]
    except (KeyError, zipfile.BadZipFile, ValueError) as exc:
        raise ValueError(f"Invalid Fabric mod JAR {path.name}: {exc}") from exc


# Resolve the dependency files required by the selected Minecraft compatibility profile.
# JARs come from the profile's local jars/ directory unless the user specifies another directory.
# Validate filenames and Fabric metadata, but do not assume this replaces Fabric's compatibility checks.

def jars_for(profile, jar_dir):
    if not jar_dir.is_dir():
        raise ValueError(f"JAR directory not found: {jar_dir}")
    files = sorted(jar_dir.glob("*.jar"))
    selected = {}
    for spec in profile["jars"]:
        matches = [p for p in files if re.fullmatch(spec["filename_pattern"], p.name)]
        if len(matches) > 1 or (spec["required"] and len(matches) != 1):
            raise ValueError(f"{spec['role']}: expected {'one' if spec['required'] else 'zero or one'} matching JAR; found {[p.name for p in matches]}. See profile.json.")
        if not matches:
            continue
        path = matches[0]
        mod_id, mod_version = jar_meta(path)
        if spec.get("minimum_version") and version(mod_version) < version(spec["minimum_version"]):
            raise ValueError(f"{path.name}: version below required minimum")
        selected[spec["role"]] = {
            "filename": path.name, "mod_id": mod_id, "mod_version": mod_version,
            "sha256": file_sha(path)
        }
    if len({r["mod_id"] for r in selected.values()}) != len(selected):
        raise ValueError("Selected JARs contain duplicate mod IDs")
    if "scripting" in selected:
        if version(selected["scripting"]["mod_version"]) != version(selected["unleashed"]["mod_version"]):
            raise ValueError("Scripting and Unleashed must be the same release")
    return selected


def triple(value):
    return isinstance(value, list) and len(value) == 3 and all(type(x) is int for x in value)


def validate_blueprint(b, path):
    """Validate the fields consumed by the reader; no interpretation as code."""
    if b.get("schema") != "copilot-captured-blueprint-v1" or b.get("id") != path.stem:
        raise ValueError(f"{path.name}: schema or filename/ID mismatch")
    if not ID.fullmatch(path.stem):
        raise ValueError(f"{path.name}: invalid blueprint ID")
    size, anchor = b.get("size"), b.get("anchor_in_capture")
    if not triple(size) or any(x <= 0 for x in size) or not triple(anchor) or any(not 0 <= a < n for a, n in zip(anchor, size)):
        raise ValueError(f"{path.name}: invalid size/anchor")
    bounds = {"min": [-a for a in anchor], "max": [n - a - 1 for a, n in zip(anchor, size)]}
    if b.get("bounds_relative") != bounds or b.get("source_outward_facing") not in ("north", "east", "south", "west"):
        raise ValueError(f"{path.name}: invalid bounds/facing")
    palette, blocks = b.get("palette"), b.get("blocks")
    if not isinstance(palette, list) or not palette or not isinstance(blocks, list):
        raise ValueError(f"{path.name}: missing palette/blocks")
    for p in palette:
        if not isinstance(p, dict) or not isinstance(p.get("block"), str) or not re.fullmatch(r"[a-z0-9_.-]+:[a-z0-9_./-]+", p["block"]):
            raise ValueError(f"{path.name}: invalid palette ID")
        props = p.get("properties")
        if not isinstance(props, dict) or any(not isinstance(v, str) for v in props.values()):
            raise ValueError(f"{path.name}: invalid state properties")
    seen = set()
    for row in blocks:
        at, i = row.get("at"), row.get("state")
        if not triple(at) or any(not lo <= v <= hi for lo, v, hi in zip(bounds["min"], at, bounds["max"])) or tuple(at) in seen or type(i) is not int or not 0 <= i < len(palette):
            raise ValueError(f"{path.name}: invalid/duplicate block position or state")
        seen.add(tuple(at))
    if not isinstance(b.get("capture_summary"), dict) or not isinstance(b.get("placement_policy"), dict):
        raise ValueError(f"{path.name}: missing capture summary/placement policy")


# Prepare files for deployment into: <gameDir>/mindcraft/mods/minecraft/
# Knowledge and parametric blueprints become native Markdown knowledge files.
# Reviewed JSON blueprints may become data embedded in a generated JavaScript reader when scripting is available.
# Never deploy private output or human-only documentation.

def pack_payloads(scripting):
    payloads = {}

    def add(name, data):
        if not MANAGED.fullmatch(name) or name in payloads:
            raise ValueError(f"Invalid or colliding pack filename: {name}")
        payloads[name] = data

    for path in sorted((ROOT / "pack/minecraft").glob("copilot-*.md")):
        add(path.name, path.read_bytes())
    if not payloads:
        raise ValueError("No Copilot knowledge files found")
    designs = {}
    for path in sorted((ROOT / "blueprints").glob("*.md")):
        if path.name == "README.md":
            continue
        if not ID.fullmatch(path.stem):
            raise ValueError(f"Invalid blueprint name {path.name}")
        add(f"copilot-blueprint-{path.stem}.md", path.read_bytes())
    total = 0
    for path in sorted((ROOT / "blueprints").glob("*.json")):
        total += path.stat().st_size
        if total > MAX_BLUEPRINT_BYTES:
            raise ValueError("Captured blueprint collection exceeds this release's 4 MiB deployment limit; split or remove reviewed designs")
        b = read_json(path)
        validate_blueprint(b, path)
        if (ROOT / "blueprints" / (path.stem + ".md")).exists():
            raise ValueError(f"One blueprint ID per design: duplicate {path.stem}")
        # Export only schema fields, not arbitrary additional keys or private annotations.
        designs[path.stem] = {k: b.get(k) for k in (
            "id", "size", "anchor_in_capture", "bounds_relative", "source_outward_facing",
            "minecraft_data_version", "palette", "blocks", "capture_summary", "placement_policy")}
    if scripting:
        for path in sorted((ROOT / "skills").glob("copilot-*.js")):
            add(path.name, path.read_bytes())
    if designs:
        lines = ["# Copilot approved captured blueprint catalog", ""]
        for name, b in designs.items():
            lines.append(f"- {name}: fixed size {b['size'][0]} × {b['size'][1]} × {b['size'][2]}, source facing {b['source_outward_facing']}.")
        lines += ["", ("If the registered copilotBlueprint tool is available, use findTools to discover it; request metadata (offset=0, limit=0) or slices (limit 1–64). Read-only; does not place blocks. Verify tool availability."
                       if scripting else "Scripting add-on not selected. Captured data is not available to the agent; request human assistance. Do not guess.")]
        add("copilot-captured-blueprint-catalog.md", ("\n".join(lines) + "\n").encode("utf-8"))
        if scripting:
            encoded = json.dumps(json.dumps(designs, separators=(",", ":"), ensure_ascii=True))
            script = f"const COPILOT_BLUEPRINTS = JSON.parse({encoded});\n".encode("utf-8")
            script += (ROOT / "blueprints/blueprint-reader.js").read_bytes()
            add("copilot-blueprints.js", script)
    return payloads


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("command", choices=["check", "install", "lock"])
    p.add_argument("--replace-pack", action="store_true", help="Explicitly back up and replace older untracked Copilot-prefixed pack files")
    args = p.parse_args()
    try:
        config = read_json(ROOT / "setup.local.json")
        name = config["profile"]
        if not re.fullmatch(r"[a-z0-9][a-z0-9_.-]{0,63}", name):
            raise ValueError("Invalid profile directory name")
        profile_dir = ROOT / "versions" / name
        profile = read_json(profile_dir / "profile.json")
        if profile.get("loader") != "fabric":
            raise ValueError("This installer supports Fabric profiles only")
        game = absolute_path(config["game_dir"], "game_dir")
        if not game.is_dir() or game == ROOT or game == game.parent or game.is_relative_to(ROOT) or ROOT.is_relative_to(game):
            raise ValueError("Select an existing dedicated Minecraft game directory, separate from the repo")
        if config["minecraft_version"] != profile["minecraft_version"] or config["java_major"] != profile["java_major"] or version(config["fabric_loader_version"]) < version(profile["min_loader_version"]):
            raise ValueError("Declared launcher versions do not meet the selected profile")
        jar_dir = absolute_path(config["jar_dir"], "jar_dir") if config.get("jar_dir") else profile_dir / "jars"
        selected = jars_for(profile, jar_dir)
        lock = {
            "profile": name, "minecraft_version": config["minecraft_version"],
            "fabric_loader_version": config["fabric_loader_version"], "java_major": config["java_major"],
            "jars": selected
        }
        lock_path = profile_dir / "jars.lock.json"
        if args.command == "lock":
            if lock_path.exists() and read_json(lock_path) != lock:
                raise ValueError("Lock differs; review/remove the old lock deliberately before recording a new one")
            if not lock_path.exists():
                atomic_write(lock_path, json_bytes(lock))
            print("Recorded exact JAR filenames, metadata and hashes. This is not a gameplay certification.")
            return
        if lock_path.exists() and read_json(lock_path) != lock:
            raise ValueError("Selected JARs or declared versions differ from jars.lock.json")
        if not lock_path.exists():
            print("NOTICE: no exact dependency lock yet. Review selected JARs and run lock after launch verification.")
        print(f"Profile: {name} (declared launcher versions; actual launcher compatibility not proved)")
        for role, item in selected.items():
            print(f"  {role}: {item['filename']} — {item['sha256'][:12]}…")

        mods = safe_child(game, game / "mods")
        pack = safe_child(game, game / "mindcraft/mods/minecraft")
        state = safe_child(game, game / "mindcraft/copilot-install.json")
        old_state = read_json(state).get("files", {}) if state.exists() else {}
        if any(not MANAGED.fullmatch(k) for k in old_state):
            raise ValueError("Invalid previous install manifest")
        payloads = pack_payloads("scripting" in selected)
        writes = []
        jar_copies = []
        deletes = []
        backups = []
        for dest in mods.glob("*.jar"):
            safe_child(game, dest)
            try:
                mod_id, _ = jar_meta(dest)
            except ValueError:
                # Unrelated JARs (including non-Fabric bridge files) are untouched.
                # Exact filename collisions are still checked below.
                continue
            for item in selected.values():
                if mod_id == item["mod_id"] and dest.name != item["filename"]:
                    raise ValueError(f"Conflicting installed mod {dest.name}; resolve manually before deployment")
        for item in selected.values():
            src = jar_dir / item["filename"]
            dest = safe_child(game, mods / src.name)
            if dest.exists():
                if file_sha(dest) != item["sha256"]:
                    raise ValueError(f"Existing JAR differs: {dest.name}; resolve manually")
            else:
                jar_copies.append((src, dest, item["sha256"]))
        for dest in pack.glob("copilot-*"):
            if dest.is_file() and MANAGED.fullmatch(dest.name) and dest.name not in payloads:
                safe_child(game, dest)
                digest = file_sha(dest)
                if old_state.get(dest.name) == digest or args.replace_pack:
                    deletes.append(dest)
                    backups.append(dest)
                else:
                    raise ValueError(f"Unmanaged or locally edited old Copilot file: {dest.name}. Back it up/review or use --replace-pack.")
        for filename, data in payloads.items():
            dest = safe_child(game, pack / filename)
            if dest.exists():
                digest = file_sha(dest)
                if digest == sha(data):
                    continue
                if old_state.get(filename) != digest and not args.replace_pack:
                    raise ValueError(f"Unmanaged or locally edited Copilot file: {filename}. Review or use --replace-pack.")
                backups.append(dest)
            writes.append((dest, data))

        workspace = config.get("enable_workspace", False)
        if type(workspace) is not bool:
            raise ValueError("enable_workspace must be true or false")
        if workspace:
            config_path = safe_child(game, game / "config/mindcraft.json")
            if not config_path.exists():
                raise ValueError("Launch Unleashed once, close Minecraft, then enable workspace")
            live = read_json(config_path)
            unsafe = live.setdefault("unsafe", {})
            current = unsafe.setdefault("workspace", {})
            output = safe_child(ROOT, ROOT / "output")
            new = {**current, "enabled": True, "dir": output.resolve().as_posix(),
                   "maxFileKb": 512, "maxTotalMb": 100, "allowRun": False}
            if new != current:
                unsafe["workspace"] = new
                backups.append(config_path)
                writes.append((config_path, json_bytes(live)))
            print("Workspace: opt-in, scoped to ignored output/; existing model/auth settings retained.")
        else:
            print("Workspace: not configured by installer (existing runtime settings unchanged).")
        print(f"Plan: {len(jar_copies)} JAR copies, {len(writes)} pack/config writes, {len(deletes)} obsolete Copilot files removed, {len(backups)} backups.")
        for src, dest, digest in jar_copies:
            print(f"  COPY {src.name} -> {dest.relative_to(game)}")
        for dest, _ in writes:
            print(f"  WRITE {dest.relative_to(game)}")
        for dest in deletes:
            print(f"  REMOVE {dest.relative_to(game)} (after backup)")
        if args.command == "check":
            print("Check only; nothing written. Close Minecraft before install.")
            return
        if backups:
            backup = ROOT / "backups" / uuid.uuid4().hex
            for dest in backups:
                target = safe_child(ROOT, backup / dest.relative_to(game))
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(dest, target)
            print("Private backup created outside agent workspace.")
        for src, dest, digest in jar_copies:
            data = src.read_bytes()
            if sha(data) != digest:
                raise ValueError(f"JAR changed after validation: {src.name}")
            atomic_write(dest, data)
        for dest, data in writes:
            atomic_write(dest, data)
        for dest in deletes:
            dest.unlink()
        atomic_write(state, json_bytes({"profile": name, "files": {n: sha(d) for n, d in payloads.items()}}))
        print("Installed. Launch the selected Fabric instance and verify knowledge and scripts in its dashboard.")
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        p.exit(1, f"Setup stopped: {exc}\n")


if __name__ == "__main__":
    main()



# Regarding existing workspaces
# Workspace access is optional and is only intended for private Copilot output.
# Modify the actual Unleashed configuration only when the user opts in after the first Minecraft launch.
# Preserve existing model settings and credentials.
# Never grant access to the entire repository or PC.
# Disable execution of scripts from the workspace.


# Regarding existing backups
# Save existing files that will be replaced or removed.
# Backups preserve their paths relative to the game directory.
# Store backups under the repository's ignored backups/ directory using a unique backup identifier.
# These may contain sensitive configuration data.
# This is not a complete backup of Minecraft world saves.


# regarding atomic_write()
# Write through a temporary file before replacing the destination to reduce the risk of leaving a partially written individual file.
# This is not a transaction covering the entire installation.

