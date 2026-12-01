# Updraft

A first-person airship adventure: scavenge supplies, repair the ship, and keep an expedition moving, alone or with a crew of up to four.

[All projects](../../README.md) · [Moving-ship networking and a concrete velocity bug](implementation.md) · [Watch the demo](https://1jamessbaxter.github.io/assets/updraft-trailer.mp4)

![Updraft airship beside a mountain camp](../../assets/updraft-hero.webp)

**Godot · GDScript** · In development

## A quick tour

- A moving ship with flight stations, cargo, and physical interactions.
- Shared ship state with locally controlled players.
- Named expeditions and checkpoint recovery.
- Development tools for inspecting gameplay and network behavior.

**The interesting part:** a player can stand on a turning ship while their own movement and the ship's movement arrive over the network at different times. The implementation uses ship-relative positions and buffered snapshots to keep those responsibilities separate.

[Read the implementation notes](implementation.md) · [Evidence & media](../../docs/evidence.md)

Project showcase — development source maintained privately.
