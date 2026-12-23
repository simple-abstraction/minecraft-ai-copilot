# Local tools and setup details

## Installer

`install.py` is a deployer for this project, not Fabric Loader. It never downloads files, starts Minecraft, calls a model, or installs Fabric itself. Point it at the game directory selected in the launcher, not the loader's own installation/cache folder. It uses the instance's conventional `mods/` directory; a nonstandard layout needs separate verification.

- `python tools/install.py check` validates the profile and previews changes.
- `python tools/install.py install` copies the selected JARs, stages Markdown and reviewed scripts in `<gameDir>/mindcraft/mods/minecraft/`, and records hashes of managed files. A conflicting installed JAR is reported rather than replaced. Later runs update managed Copilot files, back them up and remove superseded managed copies. Untracked/edited Copilot-prefixed files need explicit `--replace-pack`; review first.
- `python tools/install.py lock` records selected filenames, metadata and SHA-256 hashes in the selected profile directory. Commit only after checking the set in-game; the command does not certify that Minecraft launched. The lock includes the declared launcher versions, not personal paths. To change a lock, review and replace it deliberately.

Only the repo files are canonical. Installed Markdown/scripts are generated copies; edit the repo and redeploy. The installer checks filename patterns, Fabric metadata, declared versions, duplicate selected mod IDs and hashes, not Fabric's full dependency resolver. If an existing instance is incompatible, use a separate launcher profile rather than changing its mods blindly.

## Private world data

The Unleashed **workspace** is an optional local file tool: it gives the agent scoped access to a dedicated directory. It is not a cloud drive and the remote model does not directly browse your PC. When an agent requests a file, the client reads it and may send the relevant contents in a model request. Enable it only for data you are comfortable passing to your configured model provider.

After the first launch creates `config/mindcraft.json`, close Minecraft. Set `enable_workspace` to `true` in `setup.local.json`, then check and install again. The installer updates only the `unsafe.workspace` settings in the real config, limits access to this repo's ignored `output/`, disables running workspace scripts, and backs up the prior config outside the workspace. It does not enable HTTP or web search. A false setting leaves the existing real configuration unchanged; to revoke an already enabled workspace, close Minecraft and set `unsafe.workspace.enabled` to false in the actual config/mindcraft.json file. (The current installer treats false as do not configure workspace, not forcibly disable workspace.)

Unleashed organizes the workspace into `global/` and `servers/<world-or-server-key>/`. Name local worlds uniquely; the native key can be a world name rather than a unique save ID. The [world CSV guidance](../pack/minecraft/copilot-world-csv.md) defines the single schema and read/upsert behavior. No CSV is generated just by installing; the agent must use the file tool during authorized work. Passive collection isn't implemented. The private capture converter also writes draft designs to the global scope; approved blueprints are never stored there.

Back up `output/`, the corresponding world save and native Unleashed memory while the game is closed. Backups may include private configuration, so keep them local and secured. Never point the workspace at your entire PC, repository root, game saves or secrets. The agent can write/delete within its granted workspace; its output is not a trusted backup.

[Native workspace docs](https://docs.mindcraft-ce.com/unleashed/unsafe/) · [Knowledge retrieval](https://docs.mindcraft-ce.com/unleashed/research/) · [Dashboard API](https://docs.mindcraft-ce.com/unleashed/dashboard/)

## Backups and migration

Installer backups are stored in: backups/<unique-backup-id>/

These contain files that the installer replaces or removes. They do not constitute a complete world backup.

To preserve or transfer an individual world, close Minecraft and separately back up:

- The complete world save under <gameDir>/saves/.
- Relevant private Copilot output under output/.
- The associated native Mindcraft memory/state.

Keep these files together with the Minecraft and mod version information required to restore the world.

When restoring or transferring memory, verify world identity before using remembered coordinates.
Do not merge data from similarly named but unrelated worlds.

The Git repository contains the shared application definition, not a backup of individual gameplay.

## Blueprint capture

`capture_blueprint.py` converts an existing Structure Block NBT file into a private draft without API requests. The manual workflow and approval process are described in [blueprints](../blueprints/README.md). The generated reader uses only reviewed data. It deliberately does not invoke Python from inside Minecraft or contact a local HTTP service.
