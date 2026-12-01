# Yonduh

A voxel adventure with terrain, characters, combat, inventory, and an in-game Studio for building and tuning the world.

[All projects](../../README.md) · [Content architecture and the Godot/Rust boundary](implementation.md) · [Watch the demo](https://1jamessbaxter.github.io/assets/yonduh-trailer-v2.mp4)

![Yonduh voxel environment](../../assets/yonduh-preview-v2.webp)

**Godot · typed GDScript · Rust · JSON schemas** · In development

## A quick tour

- Explore the environments in the short in-engine trailer.
- Tune game content through the Studio.
- Organize creatures, biomes, and rules as validated data.
- Keep development tools out of the player export.

**The interesting part:** editable content and the running game use the same data registry. A separate Rust world component builds terrain, while Godot handles gameplay, presentation, and the editing interface.

[Read the implementation notes](implementation.md) · [Evidence & media](../../docs/evidence.md)

Project showcase — development source maintained privately.
