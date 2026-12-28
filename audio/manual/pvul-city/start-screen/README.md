# PVUL City — Start Screen Audio

This folder stores audio assets used only by the PVUL City title / start screen.

## File naming

- `start-screen-intro.mp3` — the main sound played when the start screen appears.
- Optional: `start-screen-car-pass.mp3` — a separate car pass-by sound, if the intro animation uses one.

## Integration notes

- Keep the original uploaded audio file unchanged until it has been reviewed and tested.
- Record the source URL, creator, license, and download date before bundling third-party audio.
- The sound should play once when the start screen is entered, not loop continuously.
- Keep the start-screen audio separate from gameplay vehicle and collision effects.
- Bundle the final approved file locally in the Android build; do not stream it at runtime.

