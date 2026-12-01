# Catland Island: treating world edits as real data

[Overview & demo](README.md) · [All projects](../../README.md)

## The editor's responsibility

The world is editable from inside the game. That means an edit is more than a visual change: it needs a persistent document, validation, and a recoverable previous version.

| Layer | Responsibility |
| --- | --- |
| In-game tools | Make and inspect authored changes |
| World document | Store the records that describe those changes |
| Persistence layer | Write valid data and retain a useful backup |
| Build/save compatibility | Refuse saves from a newer or incompatible writer |
| Player progress | Keep ordinary play state distinct from authored settings |

## One problem: a bad file must not become the backup

A naive save can replace a useful backup with the damaged file it is trying to recover from. Catland's editor fixture checks that only a previous file which parses as a valid document becomes the backup. It also checks that written bytes represent the current document and that cached validation agrees with a fresh full validation.

A separate compatibility fixture checks that an older packaged game refuses newer or development saves before loading them into the world, without modifying the files.

These are concrete persistence safeguards, not just a Save button.

## Another detail: animation policy stays out of frame-time disk work

Animation decisions are cached when the authored document changes. Per-frame animation reads that cache instead of scanning saves or writing files. Shared enabled, disabled, and review states give the editing tools a consistent way to inspect animation choices.

## Evidence

Private fixtures cover editor saving, backup eligibility, shared-document changes, and save compatibility. The test definitions were inspected for this page; no new full-game test result is claimed.

The village and clearing images show captured development environments. [Evidence notes](../../docs/evidence.md).

![A closer view of the woodland clearing](../../assets/catland-clearing.webp)
