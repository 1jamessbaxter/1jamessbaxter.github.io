# Yonduh: a game that can edit its own content

[Overview & demo](README.md) · [All projects](../../README.md)

## The boundary between tools and gameplay

```mermaid
flowchart TD
    Files["Content files and schemas"] --> Registry["Shared content registry"]
    Studio["In-game Studio"] --> Registry
    Registry --> Runtime["Godot gameplay systems"]
    Registry --> Settings["World-generation settings"]
    Settings --> Rust["Rust world generation"]
    Rust --> World["Terrain, places and world data"]
    World --> Runtime
    Runtime --> Export["Player build excludes admin tools"]
```

Godot handles gameplay, interface, and presentation. The Rust component generates world structures. Settings pass across a defined boundary; the Rust component does not independently read the content directory.

## One problem: editing tools can drift from the game

If the editor and runtime maintain separate rules, a setting can look correct in the tool but behave differently in play. Yonduh routes reads and changes through one content registry. Typed views follow changes, and schemas describe values, limits, and editing metadata.

Content entries have stable identities. Duplicating an entry creates another item of that kind; display names are separate. Shared rules live separately from individual creatures, biomes, or other entries.

The cost is more schema and data organization up front. The benefit is that runtime behavior, validation, and editing controls share a common definition.

## Keeping the player build smaller in scope

The player entry point creates the game without Studio. Admin folders are excluded from player exports, and boundary checks reject gameplay dependencies on admin code. This is a packaging boundary, not a security claim about an editor hidden behind a key.

## Evidence

The private project defines schema, boundary, export, unit, behavior, and render checks. Its source architecture and content organization were inspected; the full suite was not rerun for this portfolio update.

The [trailer](https://1jamessbaxter.github.io/assets/yonduh-trailer-v2.mp4) shows captured environments. It is not a performance benchmark or proof that every content tool is complete. [Evidence notes](../../docs/evidence.md).
