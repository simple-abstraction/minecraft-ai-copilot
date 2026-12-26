# Minecraft 26.3 — Fabric

This is the initial Copilot compatibility profile. Minecraft has successfully launched using the dependency combination below, and knowledge-guided agent interaction has been demonstrated.

## Platform requirements

- Minecraft Java Edition 26.3
- Java 25
- Fabric Loader 0.19.5 or newer

Consult the [official Mindcraft Unleashed installation guide](https://docs.mindcraft-ce.com/unleashed/install/) for upstream compatibility requirements.

## Mod dependencies

The following JAR files were used in the initial successful Copilot installation:

| Dependency | Tested version | Required |
| --- | --- | --- |
| Mindcraft Unleashed | 0.5.24+mc26.3 | Yes |
| Fabric API | 0.169.4+26.3 | Yes |
| Fabric Language Kotlin | 1.14.4+kotlin.2.5.0 | Yes |
| Baritone API Fabric | 1.20.0 | Yes |
| Mindcraft Unleashed Scripting | 0.5.24+graal25.0.4 | Optional |

Download dependencies using the sources listed in [profile.json](profile.json). Compatible alternative versions may be supported within the profile's validation rules.

Use the Baritone API Fabric build rather than the standalone build. The optional scripting add-on must match the installed Unleashed release and is required for custom executable skills and captured-blueprint reading.

Successful launch does not establish that every optional capability has been tested.

## Local dependency storage

Store downloaded JAR files in `jars/`, or specify an alternative dependency directory using `jar_dir` in `setup.local.json`.

JAR files are excluded from Git. This repository does not distribute third-party mod binaries.

## Dependency locking

After verifying a successful installation, run the following command from the repository root:

py installation/install.py lock

This generates `jars.lock.json`, recording exact dependency filenames, available mod metadata, SHA-256 hashes and declared platform versions.

Commit the reviewed lock file to share a reproducible dependency set. When upgrading dependencies, verify compatibility and generate a new lock rather than manually modifying an existing one.

A dependency lock establishes file identity, not a guarantee of compatibility or agent performance.

## Installation

Follow the [Copilot installation guide](../../installation/README.md) to configure and deploy this profile.