# PVUL-GAME-audio-ASSETS

Shared audio asset library for PVUL games.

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
- `max_files`: number of new files to import (1–500; default 120).
- `include_categories`: comma-separated exact category names. Leave blank for the default game-focused categories.

### Layout

```text
audio/sfxmint-cc0/
  vehicles/
  mechanical/
  footsteps/
  doors/
  crowds/
  ambience/
  impacts/
  interface/
  human/
  effects/
  environment/
catalog/
  sfxmint-imported.csv
  LAST_IMPORT.md
tools/
  import_sfxmint.py
.github/workflows/
  import-sfxmint.yml
LICENSES/
  SFXMint-CC0.md
```

## Godot

Copy the needed MP3 files into your game's `res://audio/` directory, or use this repository as a submodule/subtree during development. For Android exports, Godot imports audio resources into the project automatically.

## License and attribution

See [LICENSES/SFXMint-CC0.md](LICENSES/SFXMint-CC0.md). The source declares CC0 1.0; this repository's notice does not change the license of unrelated assets.
