# Installation guide

Minecraft AI Copilot extends an existing Mindcraft Unleashed installation. Start with the [official Mindcraft Unleashed installation instructions](https://docs.mindcraft-ce.com/unleashed/install/) for the underlying client mod. This guide adds the Copilot-specific setup and assumes Windows, Minecraft Java Edition and a local singleplayer test world.

The Python installer is a deployment utility, not Fabric Loader or a Minecraft launcher. It checks and copies dependencies and prepares the Copilot pack. It does not download mods, install Fabric, launch Minecraft or obtain an API key.

## 1. Prepare the prerequisites

### Minecraft, Fabric and Python

1. Install Minecraft Java Edition.
2. Install Fabric Loader for the Minecraft version in the chosen [version profile](../versions/). Create a separate launcher installation and select a dedicated game directory, rather than using your regular Minecraft instance. Create that folder if it does not exist.
3. Install Python 3 and verify it in a PowerShell or VS Code terminal:

   ```powershell
   py --version
   ```

4. Clone or download this repository to a local folder. Open the repository root in VS Code, or navigate to it from PowerShell.

The initial profile is [mc-26.3-fabric](../versions/mc-26.3-fabric/). Consult its README and `profile.json` for compatibility requirements and original download sources. Match the launcher version, Fabric Loader and Java version to your chosen profile.

### Download the JAR files

Obtain the matching versions of:

- Mindcraft Unleashed (Fabric)
- Fabric API
- Fabric Language Kotlin
- Baritone API (Fabric)
- Mindcraft Unleashed scripting add-on (optional in Unleashed; recommended for Copilot's scripted capabilities)

The following five filenames were selected by the installer in the initial 26.3 setup, which subsequently launched and exercised the knowledge pack:

| Dependency | JAR used |
| --- | --- |
| Unleashed | `mindcraft-unleashed-fabric-0.5.24+mc26.3.jar` |
| Fabric API | `fabric-api-0.169.4+26.3.jar` |
| Fabric Language Kotlin | `fabric-language-kotlin-1.14.4+kotlin.2.5.0.jar` |
| Baritone | `baritone-api-fabric-1.20.0.jar` |
| Scripting | `mindcraft-unleashed-scripting-0.5.24+graal25.0.4.jar` |

These are a working example, not a compatibility guarantee for other launcher or mod versions. Verify the profile's requirements before substituting newer files. Keep a single intended JAR per dependency in the source folder.

Store the JARs in `versions/mc-26.3-fabric/jars/` or in a separate local dependency folder. The installer will copy them to the selected game directory's `mods/` folder. Do not rename JARs to bypass version checks, or add third-party binaries to a public repository without explicit redistribution permission. The profile and lock file are the preferred way to share a dependency set.

### Prepare an Andy API account (recommended)

Andy is Mindcraft's hosted model gateway. Its anonymous free access is limited; an account and API key provide an identified allowance, subject to the provider's current limits. An account is optional for first-time installation.

1. Visit [Andy](https://andy.mindcraft-ce.com/) and sign in or create an account.
2. In the API key settings, create a key named `mindcraft-copilot`, or use an existing key.
3. Copy the actual secret value, not the key's display name. Store it securely.

Store your key as a Windows user environment variable:

1. Open the Windows Start menu and search for **Edit environment variables for your account**.
2. In the **User variables** section, choose **New** (or Edit if the variable already exists).
3. Enter variable name `ANDY_API_KEY` and paste the secret into the variable value.
4. Confirm the dialogs with **OK**. Fully close and reopen the Minecraft launcher before using the variable.

Do not paste the actual secret into the repository, the installer template, screenshots, logs or shared documentation. You will reference this variable in Mindcraft's own configuration after first launch.

## 2. Configure Copilot's installer

Close Minecraft. Run the following commands from the repository root (the folder containing `setup.example.json`).

Create your private setup file once, if it does not already exist:

```powershell
Copy-Item setup.example.json setup.local.json
```

Open `setup.local.json` in VS Code. Set:

| Field | Purpose |
| --- | --- |
| `profile` | Dependency profile folder name under `versions/`. |
| `game_dir` | Dedicated Minecraft installation's **game directory**; the installer will use its `mods/` and `mindcraft/` subfolders. This is not the Fabric Loader cache or the source JAR directory. |
| `jar_dir` | Directory containing the downloaded JARs; leave empty to use the profile's `jars/` folder. |
| `minecraft_version`, `fabric_loader_version`, `java_major` | Declare the versions you selected in the launcher/profile. |
| `enable_workspace` | Leave `false` for the first installation. Optional file access is configured after Mindcraft generates its runtime configuration. |

Use forward slashes in JSON Windows paths (for example, `C:/Users/YourName/Minecraft/copilot`). An ordinary single backslash is an escape character in JSON. Keep your local setup file out of version control; the example is the shareable template.

There are two distinct configurations: the Copilot installer uses `setup.local.json`; Mindcraft uses its own generated configuration at `<game_dir>/config/mindcraft.json`. The first specifies deployment; the second governs the actual agent, its API and its model connection.

## 3. Check and install

From the repository root:

```powershell
py installation/install.py check
```

Review the dependency selection and deployment plan. This command does not write files. It checks profile filename rules, JAR metadata when present, duplicate mod identifiers, declared versions, managed file conflicts and any available dependency lock. It is not a complete Fabric dependency resolver and cannot prove that the game will launch.

If the plan is correct:

```powershell
py installation/install.py install
```

The installer copies the JARs to `<game_dir>/mods/` and stages the Copilot knowledge pack under `<game_dir>/mindcraft/mods/minecraft/`. Applicable blueprint instructions and supported scripts are deployed there as well. The repository remains the canonical source; deployed files are runtime copies.

The installer tracks managed files and their hashes in `<game_dir>/mindcraft/copilot-install.json`. It refuses conflicting JARs and protects untracked or edited Copilot files unless replacement is explicitly chosen. Review existing conflicts and backups before using `py installation/install.py install --replace-pack`. It does not remove unrelated mods or files.

## 4. First launch and configure Mindcraft

Launch the chosen Fabric installation once to let Mindcraft create its runtime configuration. Then close Minecraft.

Open Mindcraft's generated configuration file at `<game_dir>/config/mindcraft.json`. Modify only the relevant fields below; retain the rest of the file and preserve valid JSON. See the [official configuration reference](https://docs.mindcraft-ce.com/unleashed/configuration/).

### Local singleplayer

In the `server` section, use:

```json
"autoConnect": false,
"autoReconnect": false,
"agentWithoutAutoConnect": true
```

Unleashed can be configured to connect to a Minecraft server automatically. That is unnecessary for a manually opened singleplayer world and can produce a connection-refused / getsockopt error when no server is listening. These settings allow the agent to run when you manually enter a world.

### Local dashboard

In the `api` section, ensure `"enabled": true`. Keep the bind address local (`127.0.0.1`) and use the configured port (normally `8081`).

With Minecraft running, navigate to the configured bind address and port to open the local dashboard, normally [http://127.0.0.1:8081](http://127.0.0.1:8081).

This is Mindcraft's own local control API and dashboard, not the Andy model endpoint. Do not expose the dashboard to the internet. If you configured an API auth key, use the authenticated dashboard as described in the official documentation.

### Andy model provider

If using your Andy API key, update the matching fields in Mindcraft's `llm` section:

```json
"provider": "andy",
"baseUrl": "https://andy.mindcraft-ce.com/api/v1",
"apiKey": "env:ANDY_API_KEY",
"model": "auto/mindcraft"
```

The configuration stores a reference to the Windows environment variable, not its secret value. The model router selects a model through Andy; availability and allowance vary. Review the dashboard's Brain, Task and RP configurations and test the active endpoints; role-specific overrides may need separate attention.

Save the file, fully restart the launcher if you changed environment variables, then launch Minecraft again. The official [Andy documentation](https://docs.mindcraft-ce.com/) is the source for provider-specific authentication and limits.

## 5. Launch and verify

1. Launch the configured Fabric instance and open a new or backed-up singleplayer test world.
2. Open the local dashboard.
3. Confirm that the model endpoint tests succeed and that the agent is connected to the current world.
4. Verify knowledge retrieval by opening the dashboard's local knowledge endpoint (if using the default port): [world orientation query](http://127.0.0.1:8081/api/knowledge?q=world%20orientation&mod=minecraft). For a different bind address or port, adjust the URL. Local API authentication may be required if you configured it.
5. In the dashboard's agent message field, request: `COPILOT ACT. Perform world orientation only. Retrieve the Copilot orientation procedure, inspect your surroundings, report what you find and wait. Do not move or modify the world.`
6. Verify that the agent retrieves the Copilot procedure, reports the current world and nearby landmarks, and takes no movement or building action. Check the dashboard log rather than relying on a verbal claim.
7. If the results are successful, test one small bounded task at a time. Close the game when finished to stop inference reliably until Copilot's runtime control enforcement is implemented.

The four Copilot control states are described in the [control specification](../pack/minecraft/copilot-00-control.md). They are knowledge-based instructions today, not an implemented hard off switch. In particular, `passive` and `chill` are recommended settings for manual handoff, not proof that all reflexes or requests have stopped. Do not enable unattended autonomy for initial testing.

### Record the dependency set

After verifying a successful launch, close Minecraft and run:

```powershell
py installation/install.py lock
```

The lock records the selected filenames, available metadata, SHA-256 hashes and declared launcher versions for reproducibility. It contains no personal path information and does not certify compatibility. Commit the reviewed profile and lock if you want to share the tested dependency set. Change the lock deliberately when changing dependencies.

## 6. Optional: enable the private runtime workspace

The knowledge pack and registered scripts do not require general filesystem access. Enable this option only when ready to test persistent CSVs and generated files.

1. First complete the launch and configuration steps above so Mindcraft's configuration exists.
2. Close Minecraft.
3. In `setup.local.json`, set `"enable_workspace": true`.
4. Run the installer again from the repository root:

   ```powershell
   py installation/install.py check
   py installation/install.py install
   ```

This opt-in modifies Mindcraft's `unsafe.workspace` configuration to point at the repository's private `output/` directory. The installer uses a 512 KB per-file cap, 100 MB total cap and `allowRun: false`. It does not enable web search or HTTP access. Confirm the resulting configuration before relaunching.

The workspace exposes scoped file operations (including deletion) to the agent. Read files might be included in hosted model requests. Never make the entire repository, your user directory, Minecraft saves or secret files the workspace root. Keep personal data out of the workspace and maintain separate backups.

Mindcraft divides the workspace into `global/` and `servers/<world-or-server-key>/`. A singleplayer key can be derived from the world's name, so give different test worlds distinct names and confirm the active identity before writing. Draft blueprints belong in `global/blueprints/drafts/`, not an approved runtime library.

### Verify world memory and CSV output

After launching and entering the intended world, confirm that Mindcraft exposes its workspace capability. Ask the agent to inspect the active server-scoped space, read any existing world file, and report its location without moving. Then ask it to follow the [world CSV procedure](../pack/minecraft/copilot-world-csv.md) and record one explicitly confirmed waypoint, using the existing schema and avoiding duplicates.

Inspect the actual CSV in `output/servers/<world-or-server-key>/` and confirm that the row is correct. Ask the agent to read the row back. Restart Minecraft, return to the same world and verify it can retrieve the saved row without inventing coordinates.

This is an explicit agent-triggered test, not automatic collection. The knowledge file defines how to read and write the data; it does not create files by itself. Do not infer persistence merely from a model response. Mindcraft's native world memory (waypoints, containers and notes) remains separate; verify it with recall or the local `/api/memory` endpoint and preserve its native state.

To revoke workspace access, close Minecraft, set `unsafe.workspace.enabled` to `false` in Mindcraft's runtime configuration, and set `enable_workspace` to `false` in your installer settings. Merely changing the installer option to false leaves existing runtime settings unchanged. Restart the game.

## 7. Updates, backups and sharing

Close Minecraft before installing updated Copilot files. Repeat the check/install steps whenever you update the canonical knowledge pack, approved blueprints or supported scripts.

The installer backs up managed files that it overwrites or removes, including applicable configuration changes, under `backups/<unique-backup-id>/` in the repository. Backups may contain private configuration data. They are not complete world or agent-history backups.

For a portable personal setup, separately back up the following with Minecraft closed:

- World saves under `<game_dir>/saves/`.
- Mindcraft's relevant native state, including `<game_dir>/mindcraft/bot-state.json`.
- Your private Copilot `output/` data.
- Your private configuration and exact dependency selection, excluding any actual API secrets from shared copies.

Keep world data paired with the matching game version, world identity and native/CSV memory. Restore carefully and test using a copy. Use secure local or private backup storage for personal worlds and configurations rather than publishing them to GitHub.

Share the public version profile and appropriate lock, your reviewed knowledge files, and approved [blueprints](../blueprints/README.md). If sharing a world save separately, review it for personal data first and agree on versions. The blueprint guide explains how to capture a design without distributing the original world.

## Future installer improvements

The installer presently manages deployment and optional workspace configuration. Future work may automate safe post-first-launch settings for local singleplayer, the dashboard and provider/model selection, with validation and backups. Keep secret values outside the installer and retain the separation between the installer and Mindcraft's own runtime configuration.
