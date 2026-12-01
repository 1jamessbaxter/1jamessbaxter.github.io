# Updraft: staying aboard a moving world

[Overview & demo](README.md) · [All projects](../../README.md)

## Who owns the state

```mermaid
flowchart TD
    Input["Player interaction"] --> Request["Request to host"]
    Request --> Host["Host validates shared changes"]
    Host --> Ship["Ship, cargo, hazards and progress"]
    Ship --> Snapshots["Snapshots and state events"]
    Snapshots --> View["Client interpolation and display"]
    Movement["Local player movement"] --> Pose["Ship-relative pose while aboard"]
    Pose --> Host
```

The host owns flight and shared world state. Players control their own movement. Solo play uses the same host-side path with no connected guests.

Moving riders are described relative to the ship, so turning the ship and moving the player do not compete over unrelated world-space positions. Buffered snapshots smooth uneven network delivery; shared actions are validated by the host.

## One concrete bug: dropped cargo inherited motion twice

The architecture notes record a dropped-box problem: ship velocity was being added twice. A release or throw aboard the ship needs the intended relative velocity plus the ship's motion once. Loose items then move in world space.

That distinction matters beyond boxes. Riding, throwing, leaving a station, and jumping off the ship all cross between local and world motion. Treating the conversion explicitly makes those interactions easier to reason about.

## Recovery and diagnostics

| Concern | Approach |
| --- | --- |
| A friend joins mid-flight | Send full shared state and place them relative to the deck |
| Uneven packet arrival | Buffer snapshots and interpolate playback |
| Expedition failure | Restore a checkpoint through the progress/save systems |
| Network troubleshooting | Inspect timing, packet loss, playback delay, and upload by message kind |

## Evidence

The private test collection includes real game interaction checks, host/client pairs, lag probes, and screenshot tools. The public [trailer](https://1jamessbaxter.github.io/assets/updraft-trailer.mp4) demonstrates the captured game presentation; it does not establish internet co-op reliability.

Room-code networking and Steam invitation integration have different readiness requirements. No claim of a verified public Steam release is made here. [Capture and verification scope](../../docs/evidence.md).

![The airship deck](../../assets/updraft-deck.webp)
