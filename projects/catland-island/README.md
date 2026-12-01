# Catland Island

A 2D woodland game about cats, village life, and exploration. The world includes tools for editing and inspecting it while the game is running.

[All projects](../../README.md) · [Editor persistence, backups, and compatibility guards](implementation.md) · [Watch the demo](https://1jamessbaxter.github.io/assets/catland-trailer.mp4)

![Woodland cottages, paths, bridges, and river](../../assets/catland-village.webp)

**Godot · GDScript** · In development

## A quick tour

- Explore the village and woodland environments shown in the trailer.
- Use in-game editing tools to change the world.
- Keep authored world changes separate from ordinary play progress.
- Review animation choices through shared controls.

**The interesting part:** an in-game editor needs the same care as any document editor. Changes must survive saving, bad data must not replace a useful backup, and an older build must refuse a save it cannot safely read.

[Read the implementation notes](implementation.md) · [Evidence & media](../../docs/evidence.md)

Project showcase — development source maintained privately.
