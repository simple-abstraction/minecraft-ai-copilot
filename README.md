# Minecraft AI Copilot

A local-first Minecraft companion built on Mindcraft Unleashed. Play normally, hand off bounded tasks, and gradually develop a world-aware assistant that can gather resources, maintain settlements, build shared designs and remember important locations.

The project adds human-authored guidance and reusable assets to Unleashed; it does not train a new model or replace the Minecraft client. The agent runs inside your local game. Andy is the default hosted inference gateway, not the controller. Other compatible models can be configured later.

**v0.4 — knowledge and installation foundation.** The installer and blueprint converter are implemented and checked against synthetic files. Blueprint tool registration, gameplay, CSV recall and controller behavior still require live verification.

## Project layout

| Folder | Purpose |
| --- | --- |
| [pack/minecraft/](pack/minecraft/) | Agent-facing knowledge: control, spatial vocabulary, procedures, world orientation and strategy. |
| [blueprints/](blueprints/) | Approved, shareable designs; the installer deploys the relevant runtime representation. |
| [skills/](skills/) | Actual executable Unleashed extensions, not prose instructions. |
| [versions/](versions/) | Minecraft/Fabric compatibility profiles and exact dependency locks when recorded. |
| [tools/](tools/) | Local installer, capture converter and technical setup notes. |
| output/ | Private world data and unreviewed capture drafts; never committed. |

## Setup

### 1. Install the prerequisites

- Minecraft Java Edition and a dedicated Fabric launcher installation pointing to its own game directory.
- Python 3.10+ for the installer and manual blueprint converter (standard library only).
- A compatible model endpoint. Andy's free account is the initial choice; provider allowances apply.

The first profile is [Minecraft 26.3 / Fabric](versions/mc-26.3-fabric/README.md). The upstream reference requires Java 25, Fabric Loader 0.19.5 or newer, an Unleashed build for the 26.3 compatibility group, Fabric API 0.163.0+26.3, Fabric Language Kotlin 1.14.2 or newer and Baritone API 1.20.0. An optional matched Unleashed scripting JAR enables executable skills.

Use the [official Unleashed installation page](https://docs.mindcraft-ce.com/unleashed/install/) and the sources in the profile. Do not mix JARs from different Minecraft compatibility groups. The profile is a documented starting point, not a measured working lock for a particular installation.

### 2. Configure the installer

Clone or extract this repository, then open a PowerShell terminal at its root. Copy the shared example to a private local settings file:

```powershell
Copy-Item setup.example.json setup.local.json
```

Edit `setup.local.json`: enter the actual **game directory** from the Fabric installation in the Minecraft Launcher (the directory that contains mods and config), the chosen profile and actual launcher versions. Use forward slashes in Windows JSON paths. Put the JARs into the selected profile's `jars/` folder, or set `jar_dir` to an existing directory containing those files. Neither downloaded JARs nor private settings are committed.

### 3. Check and install

Close Minecraft completely, then run:

```powershell
python tools/install.py check
python tools/install.py install
```

Check previews the deployment without changing files. Install validates selected JARs, places them in the active instance's mods folder, deploys the knowledge and blueprint references, and installs applicable scripts. After the first successful launch, rerun the installer whenever shared knowledge or designs change. Existing unrelated mods and model settings are preserved. If migrating older locally edited Copilot pack files, review the differences and use `--replace-pack` only when you intend to replace them; copies are backed up privately.

### 4. Launch and connect

Launch the selected Fabric instance. On first launch, Unleashed creates its real configuration. Follow [the model setup guide](https://docs.mindcraft-ce.com/unleashed/install/#point-it-at-a-model), enable the local dashboard and manual world joining if needed, and sign in to Andy in the dashboard. The usual local address is `http://127.0.0.1:8081/`; use your configured port if different. Do not put your account credentials or live mod configuration into Git.

Verify pack retrieval with [Unleashed's knowledge endpoint](http://127.0.0.1:8081/api/knowledge?q=copilot%20world%20orientation&mod=minecraft) and, with the scripting add-on, check [registered scripts](http://127.0.0.1:8081/api/scripts). Authentication may be required on a configured dashboard. See [technical setup notes](tools/README.md) for private workspace setup and dependency locking.

### 5. Play and improve

Use a backed-up local test world. Start with one small objective, e.g. ask the agent to read the orientation procedure and identify nearby places without moving, then authorize a small resource task. Confirm each result in the game. Treat the control words OFF, OBSERVE and ACT as the intended control contract, not implemented hard switches: quit Minecraft if you need a definite stop to outbound requests or game automation.

See [blueprints](blueprints/README.md) for design creation and sharing. Record an exact dependency lock once the selected JAR set actually launches. Keep private backups of the game save, native agent memory and output together.

## Not yet established

- A hard OFF/OBSERVE/ACT controller and seamless manual-to-agent handoffs.
- Automatic, world-scoped CSV observation, recall and death checkpoints.
- In-game native structure capture with complete state export, and a deterministic survival blueprint builder.
- Reusable gameplay skills beyond the initial captured-blueprint reader integration.
- Local model deployment, model comparisons, budgets beyond provider/native limits, modpack or multiplayer compatibility.

See [ROADMAP.md](ROADMAP.md) for the working sequence.

## Sharing and contributing

Share reviewed original knowledge, skills, blueprints and dependency manifests. Keep personal mod configurations, tokens, saves, output and private strategies out of the repo. Review generated captures before promotion and check third-party redistribution terms rather than bundling JARs. Select a license for the project's original work before inviting reuse; this is an independent project, not an official Mindcraft release.
