# Minecraft AI Copilot

A local-first companion project for Mindcraft Unleashed. The human pilot directs exploration, architecture and important decisions; the agentic copilot performs bounded gameplay and remembers meaningful world context.

## Repository layout

- `pack/minecraft/`: **single source of truth for AI guidance**. Install these Markdown files only. Control, vocabulary, strategies and procedures live here.
- `blueprints/`: reviewed, shareable original blueprints, not automatically installed.
- `tools/capture_blueprint.py`: converts a game-exported Java structure into a private, reviewable blueprint draft; no model/API requests.
- `output/`: private runtime workspace and draft outputs; ignored by Git. The real files are created locally as needed.
- `ROADMAP.md`: implementation milestones.

There is no inert configuration folder, separate human strategy documentation, or empty skills directory.

## 1. Install knowledge
Use a compatible [Mindcraft Unleashed](https://docs.mindcraft-ce.com/unleashed/install/) installation with a working model endpoint. Close Minecraft for the first copy. In the launcher, locate the active game directory containing `config/mindcraft.json`. Copy all `pack/minecraft/copilot-*.md` into its `mindcraft/mods/minecraft/` folder (not the game-root mod JAR folder). Remove only superseded Copilot files; preserve other packs and back up edited guidance.

Restart Minecraft. Check [knowledge retrieval](http://127.0.0.1:8081/api/knowledge?q=copilot%20control%20world%20orientation&mod=minecraft) while the dashboard runs. Ask the Brain to consult the orientation and control documents, classify the world without moving, and report candidate places. The local search verifies loading, not obedience. If Andy returns 429, wait for quota; if 400/404, inspect the upstream error.

Unleashed indexes and selectively includes Markdown in model context. Both Brain and Task can search it. Local retrieval is not model training or an additional inference service. A broad prompt with many retrieved files can increase input tokens; a concise procedure can reduce replanning. The default documented character budgets are 6000 each for inline pack content and retrieval context. Do not assume every rule is included in every call. See [knowledge research](https://docs.mindcraft-ce.com/unleashed/research/) and [pack format](https://docs.mindcraft-ce.com/unleashed/scripting/).

Mindcraft's Brain is planner, Task is executor, and RP is conversational layer. Andy is the optional hosted inference gateway (and name of specialized models); the application can choose other compatible models via its dashboard. No AWS, paid API or new model is required here.

## 2. Controls: known limitation
See `copilot-00-control.md` for the authoritative OFF/OBSERVE/ACT contract. These are **desired commands**, not built-in globally enforced mode switches. Dashboard pause/stop target particular actions; disabling Brain can activate the single-loop legacy agent. Markdown cannot intercept commands before inference or prevent background actions. For a guaranteed halt of local inference initiation, quit Minecraft completely; this is not a seamless in-game handoff. Do not rely on an OFF response from the LLM. A verified local controller/mod change must gate all outbound inference and game inputs, discard late responses and permit local reactivation. Until then remain supervised. See [dashboard API](https://docs.mindcraft-ce.com/unleashed/dashboard/).

## 3. Optional world CSV workspace (usable through native tools)
Native persistent memory remains available without extra file permissions. Inspect `http://127.0.0.1:8081/api/memory` and keep its state paired with each world. For the CSV extension, deliberately enable the scoped **workspace** ability only if you accept model-mediated file reads/writes. Do not enable network access or script execution simply to store CSV.

While Minecraft is closed, merge these fields into the existing `unsafe.workspace` object in the real `config/mindcraft.json` (do not replace the entire config):
```json
{
  "enabled": true,
  "dir": "C:/path/to/minecraft-ai-copilot/output",
  "maxFileKb": 512,
  "maxTotalMb": 100,
  "allowRun": false
}
```
Replace the path with your actual dedicated output directory; never give the agent the repo root, game saves, or secret directories. Keep other unsafe abilities off. Start Minecraft. In ACT, ask: “Consult the Copilot world CSV procedure. Open the current world workspace, verify its world identity, read places.csv if present or initialize its header. Report the existing places without moving.” Ask it to record a confirmed home; verify the actual file and native memory.

Unleashed creates `global/` and per-world/server folders under `servers/`; use the actual generated world name/key and give worlds unique names, since names alone are not reliable identities. A world-specific `places.csv` is created by the workflow rather than a prepopulated sample. Example:
```text
output/
  servers/<actual-world-key>/places.csv
  global/blueprints/drafts/
  global/blueprints/approved/
```
The exact schema/read/write rules are in the knowledge pack, not duplicated here. The workspace supports file reads/writes but they are model-directed, not continuously automatic. No passive collector or join hook exists in this project yet. Avoid concurrent writers; verify the result, and keep private backups of output, the corresponding world save and native state while Minecraft is closed. See [workspace documentation](https://docs.mindcraft-ce.com/unleashed/unsafe/).

## 4. Capture a blueprint without hand-writing JSON
In a local creative world where you have operator permission, build an original structure. Use a Java Structure Block in Save mode (e.g. `/give @s minecraft:structure_block`), select the exact bounding box, exclude entities, and manually save to disk. The capture is a game-generated .nbt file under the world's `generated/<namespace>/structure` directory (older versions may use `structures`). Confirm the minimum corner, door/anchor offset in x,y,z from that corner, and source outward facing. Structure Block captures are limited to a selected volume; use several captures for larger buildings.

Run from the repo root with Python 3 (no third-party dependency):
```powershell
python tools/capture_blueprint.py "C:/path/to/house.nbt" --id starter-house --anchor 2 1 0 --facing north
```
The offsets above are examples: use the actual anchor in your capture. The script writes a JSON draft to `output/global/blueprints/drafts/` including exact palette block states and block offsets, air/void and omitted-cell summary. It excludes entities and block-entity payloads (e.g. chest contents/sign text), rejects unsupported alternate palettes, and does not modify the world, infer structural intent or use a model. Review the design and copy approved original JSON into `blueprints/`. If you want the agent to see a reviewed design through workspace, copy it to `output/global/blueprints/approved/` as well. No automated survival placement executor is included. Large files may exceed workspace caps; use smaller sections or a deterministic future executor rather than sending whole captures to a model.

[Structure file format](https://minecraft.wiki/w/Structure_file) · [Structure Block](https://minecraft.wiki/w/Structure_Block)

## 5. Iterate
Edit a relevant knowledge document, deploy it, verify retrieval and play. Commit reviewed shared files. Do not commit game saves, live configuration, secrets, private strategies, raw CSV output or draft captures. Future executable skills are reusable programmed operations (e.g. build wall segment, gather/deposit loop), unlike Markdown procedures. Add their actual implementation only when useful. Choose a license for original shared material before allowing reuse; this is an independent project, not an official Mindcraft release.

### Sharing project assets

There are three independent types of sharing.

**Application and dependencies:** Share the repository and its version profiles. Use jars.lock.json to reproduce a verified dependency selection.

**Blueprints and skills:** Share reviewed original designs and executable skills through their respective repository folders. Rerun the installer after adding or changing an approved asset.

**Minecraft worlds:** Exchange world saves separately from the Git repository. Verify the Minecraft version and required mods before opening a shared world.

Private world memory and Copilot output are not included when someone clones this repository. Transfer those files separately only when intentionally transferring an existing world and its associated agent memory.