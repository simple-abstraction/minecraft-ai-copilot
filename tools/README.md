# Local tools and setup details

## Installer

`install.py` is a deployer for this project, not Fabric Loader. It never downloads files, starts Minecraft, calls a model, or installs Fabric itself. Point it at the game directory selected in the launcher, not the loader's own installation/cache folder. It uses the instance's conventional `mods/` directory; a nonstandard layout needs separate verification.

- `python tools/install.py check` validates the profile and previews changes.
- `python tools/install.py install` copies the selected JARs, stages Markdown and reviewed scripts in `<gameDir>/mindcraft/mods/minecraft/`, and records hashes of managed files. A conflicting installed JAR is reported rather than replaced. Later runs update managed Copilot files, back them up and remove superseded managed copies. Untracked/edited Copilot-prefixed files need explicit `--replace-pack`; review first.
- `python tools/install.py lock` records selected filenames, metadata and SHA-256 hashes in the selected profile directory. Commit only after checking the set in-game; the command does not certify that Minecraft launched. The lock includes the declared launcher versions, not personal paths. To change a lock, review and replace it deliberately.

Only the repo files are canonical. Installed Markdown/scripts are generated copies; edit the repo and redeploy. The installer checks filename patterns, Fabric metadata, declared versions, duplicate selected mod IDs and hashes, not Fabric's full dependency resolver. If an existing instance is incompatible, use a separate launcher profile rather than changing its mods blindly.

### Initial installation

1. Create a dedicated Fabric installation in Minecraft Launcher with its own game directory.
2. Download the compatible JAR files and move into `versions/mc-26.3-fabric/jars/`.
3. Close Minecraft.
4. Open the repository root in VS Code and open a PowerShell terminal.

5. Confirm Python is installed:
   ```powershell
   py --version
   ```

6. Create a private setup configuration:
   ```powershell
   Copy-Item setup.example.json setup.local.json
   ```

7. Edit `setup.local.json` with the actual game directory
   and dependency versions. Use forward slashes in paths.
   Leave `jar_dir` blank to use the selected version's
   JAR directory.

8. Preview and validate the installation:
   ```powershell
   py tools/install.py check
   ```

9. If validation succeeds, execute the installation:
   ```powershell
   py tools/install.py install
   ```

### First-launch mindcraft configuration

Mindcraft Unleashed defaults to automatically connecting to a Minecraft server. For local single-player gameplay, close Minecraft and update the generated `<gameDir>/config/mindcraft.json` file.

Within the existing `server` section, set:
```json
"autoConnect": false,
"autoReconnect": false,
"agentWithoutAutoConnect": true
```

Within the `api` section, set `"enabled": true` to enable the local dashboard. Note the 'bindAddress' and 'port' values in the 'api' section in order to open the local dashboard (default: http://127.0.0.1:8081).

Save and relaunch Minecraft. These settings prevent automatic server connection errors while allowing the agent to operate in manually selected worlds.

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



### Configure Andy API

Reference the [official Mindcraft Unleashed installation guide](https://docs.mindcraft-ce.com/unleashed/install/).

Andy provides hosted AI inference with a free allowance.

1. Sign into https://andy.mindcraft-ce.com.
2. Navigate to API Keys and create a key named
   `mindcraft-copilot`, or reuse an existing key.
3. Copy and securely store the API key.
4. On Windows:
   - Open the Start menu.
   - Search for "Edit environment variables for your account".
   - Open the matching result.
   - Under "User variables", click New.
   - Variable name: `ANDY_API_KEY`
   - Variable value: the actual API key.
   - Click OK to save.
5. Close Minecraft and open `<gameDir>/config/mindcraft.json`.
   Update the following fields within the existing `llm` section:

   ```json
   "provider": "andy",
   "baseUrl": "https://andy.mindcraft-ce.com/api/v1",
   "apiKey": "env:ANDY_API_KEY",
   "model": "auto/mindcraft"
   ```

6. Fully restart Minecraft Launcher, launch Minecraft,
   and test the connection through the local dashboard.

Never commit API keys to GitHub.


## Future installer improvements

Extend the installer to configure Mindcraft Unleashed automatically after its first launch generates `config/mindcraft.json`.

Support configurable settings for:

- Local single-player operation and server connections.
- Local dashboard access.
- Model provider, base URL and model selection.
- API key environment variable references.

Preserve existing user settings unless explicitly authorized to replace them. Back up configuration files before modification.

The installer must never collect, expose or store actual API secrets. Authentication remains managed by the user.


### Launch and verify

1. Fully restart Minecraft Launcher.
2. Launch the configured Fabric installation.
3. Open the local Mindcraft dashboard using the configured
   bind address and port (default: http://127.0.0.1:8081).
4. Test the Brain, Task and RP model connections.
5. Verify knowledge retrieval by opening:

   http://127.0.0.1:8081/api/knowledge?q=world%20orientation&mod=minecraft

6. Enter a local test world.