# PVUL-GAME-audio-ASSETS

Shared asset library for PVUL games: audio, character sprites, and other reusable game resources.

## Character sprites — 32-pixel Human Sprites

Imported the CC0 character pack by **cyanowl** from the OpenGameArt collection indexed in Hugging Face's [OpenGameArt-CC0 dataset](https://huggingface.co/datasets/nyuuzyou/OpenGameArt-CC0).

- License: **CC0 1.0 Universal**.
- Original OpenGameArt source: https://opengameart.org/content/32-pixel-human-sprites
- Source mirror used for reproducible file retrieval: https://github.com/zuujis-cc0/opengameart-2d-art-27/tree/main/32-pixel-human-sprites
- Includes the 8-frame side-walking strip, base sprite sheet, hair sheet, and clothing animation previews.
- Original creator: **cyanowl**.
- The source pack is retained unchanged; see [LICENSES/32-Pixel-Human-Sprites-CC0.md](LICENSES/32-Pixel-Human-Sprites-CC0.md).

### Layout

```text
characters/
  32-pixel-human-sprites/
    Human_Sprites_Smooth_SideWalking_strip8_0.png
    human_sprites_0.png
    human_sprites_hair.png
    human_sprites_0_HOODIE.gif
    human_sprites_0_JEANS.gif
    human_sprites_0_SHOES.gif
    human_sprites_ALL.gif
```

The side-walking strip is suitable for side-view 2D games. Keep sprite assets local to each game build; do not make runtime gameplay depend on Hugging Face or another remote host.

## SFXMint CC0 sound effects

This repository includes a curated subset of the [SFXMint CC0 Sound Effects dataset](https://huggingface.co/datasets/flreey/sfxmint-cc0-sound-effects).

- Upstream dataset declares **CC0 1.0 Universal**.
- The upstream card lists 7,335 sounds in the full SFXMint library catalog and 294 embedded preview samples.
- The importer reads the full `catalog.csv`, then downloads selected MP3 files directly from SFXMint.
- Every imported MP3 is checked against the SHA-256 published in the catalog.
- Sounds are AI-generated according to the upstream dataset card. Review them before shipping and check platform disclosure requirements.

### Run the importer

Open **Actions → Import SFXMint CC0 game audio → Run workflow**.

Default import: up to 120 new sounds from game-relevant categories. The workflow can be rerun; already imported files are skipped. A monthly scheduled run checks for additional items.

Optional workflow inputs:
- `max_files`: number of new MP3 files to import (1–500; default 120).
- `include_categories`: comma-separated exact category names. Leave blank for the default game-focused categories.

## Godot

Copy the needed MP3 files into your game's `res://audio/` directory, or use this repository as a submodule/subtree during development. For Android exports, Godot imports audio resources into the project automatically.

## License and attribution

See the individual files in `LICENSES/`. Each asset retains its upstream license; this repository's notices do not change the license of unrelated assets.
