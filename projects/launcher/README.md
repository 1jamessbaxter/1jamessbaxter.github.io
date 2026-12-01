# Game Launcher

A desktop app for installing, updating, and playing my games without juggling ZIP files or guessing which save goes with which version.

[All projects](../../README.md) · [Download verification, save isolation, and failure recovery](implementation.md)

![Launcher library with game and version controls](../../assets/launcher-library.webp)

**Godot · GDScript · JavaScript tooling** · Active development

## A quick tour

- Switch between games and the versions available to a playtester.
- Download an update, keep the previous installation, and continue on the right save.
- Check installed files and repair a damaged version.
- Walk through hosting or joining with an explanation when a step fails.

**The interesting part:** an update is both a file-management problem and a save-compatibility problem. The launcher treats those separately, so a download finishing does not silently hand a newer save to an older game.

The screenshots use sample preview data. Download labels and example players are not current release information.

![Launcher play screen](../../assets/launcher-play.webp)

[Read the implementation notes](implementation.md) · [Evidence & media](../../docs/evidence.md)

Project showcase — development source maintained privately.
