# Version profiles

A profile describes a compatible Minecraft, Fabric Loader, Java and mod-JAR combination. A lock records the exact files actually selected, including hashes. This keeps upgrades deliberate and gives friends a reproducible starting point without shipping third-party binaries.

Start with [26.3 Fabric](mc-26.3-fabric/README.md). To support another Minecraft or loader version, first verify upstream support, then create a new profile directory with the same manifest format, official sources and a local `jars/` folder. Do not edit an established lock to pretend that a different set was tested. The installer currently targets Fabric only.
