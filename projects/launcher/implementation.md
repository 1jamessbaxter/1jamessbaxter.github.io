# Game Launcher: installs that can recover

[Overview & screenshots](README.md) · [All projects](../../README.md)

## How it fits together

```mermaid
flowchart TD
    UI["Launcher interface"] --> Catalog["Access gate and release catalog"]
    Catalog --> Download["Resumable download"]
    Download --> Verify{"Files match manifest?"}
    Verify -->|No| Retry["Keep staging files; retry or repair"]
    Retry --> Download
    Verify -->|Yes| Install["Register installed version"]
    Install --> Profile["Select isolated save profile"]
    Profile --> Game["Start game"]
```

The Godot interface handles the player-facing workflow. JavaScript tooling handles packaging and owner release jobs. Downloads are staged and checked before being registered as installed.

## One problem: an update is not a save migration

Installing version B beside version A is straightforward. Letting A open a save already changed by B is where data can be lost.

The launcher keeps separate profiles for Stable, Testing, hosting, and practice. A channel's save follows that channel; when the new version first starts, the old version retains a frozen copy. Save locks prevent two processes from opening the same profile. Imports go from older to newer after a snapshot.

This uses more disk space than replacing everything in place. It makes the version/save relationship explicit and keeps the previous installation available.

## Failure paths worth handling

| Situation | Implemented behavior |
| --- | --- |
| Connection drops | Resume the download; obtain a fresh link when required |
| File does not match | Do not register the installation; allow repair |
| Download is cancelled | Retain the recovery path instead of presenting a complete install |
| Installed files fail verification | Offer Download again when the version is still available |
| Another process owns the save | Stop and explain the lock |
| Development update fails verification | Keep the last verified play copy available |

## Evidence

The private download fixture exercises interrupted transfers, ignored range requests, expired links, corrupt files, rate limits, cancellation, repair, and launcher updates against a local stand-in store. Save fixtures cover profile selection and compatibility. These are inspected test cases, not a claim that the entire suite was rerun for this write-up.

The [screenshots](README.md) show the actual interface with sample data. They do not demonstrate a live production download. [Verification scope](../../docs/evidence.md).
