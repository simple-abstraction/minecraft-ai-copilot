# Minecraft 26.3 — Fabric

This is a compatibility reference, not proof that exact files have been play-tested together. The upstream [installation guide](https://docs.mindcraft-ce.com/unleashed/install/) currently lists Java 25, Fabric Loader 0.19.5+, Fabric API 0.163.0+26.3, Fabric Language Kotlin 1.14.2+, Baritone **API** 1.20.0, and the Unleashed Fabric build for 26.3 (reference release 0.5.24).

Download the four required JARs from the sources in [profile.json](profile.json). The matching Unleashed scripting add-on is a fifth, optional JAR; it is required for executable Copilot skills and captured-blueprint reading. Do not use the Baritone standalone build or mix Unleashed add-on releases.

Put your downloads in `jars/`, or set `jar_dir` in your private setup configuration to the folder where you already have them. This repository does not distribute third-party JARs.

After you verify this set in Minecraft, run `python tools/install.py lock` from the repository root to create `jars.lock.json` with exact filenames, mod metadata, SHA-256 hashes and declared launcher versions. Commit that lock if you want to share the exact dependency set. The lock records file identity, not proof of compatibility or agent performance. Leave the template unlocked until the actual set is selected. If the selected JARs use different filenames/versions than the reference, review the profile against their official compatibility information first; do not silently bypass checks.


## Where to store dependencies

Download the required JAR files into the local jars/
subfolder, or specify an existing dependency directory
using jar_dir in setup.local.json.

The optional scripting add-on enables executable Copilot
skills. For Unleashed 0.5.24, the matching reference file is:

mindcraft-unleashed-scripting-0.5.24+graal25.0.4.jar

Always match the installed Unleashed release.

The local jars/ directory is excluded from Git.
After verifying the installation, generate and share
jars.lock.json instead of publishing the JAR files.

Compatibility references are not equivalent to a
confirmed working installation.