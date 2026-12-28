# PVUL City — Manually Curated Audio

This directory contains manually selected, reviewed audio assets for PVUL City.
Keep original source files here before integrating selected assets into the Godot game.

## Categories

- `weapons/` — firearms, weapon handling and reload sounds.
- `impacts/` — vehicle collisions, crashes and other impact effects.
- `vehicles/car/` — passenger car engines and vehicle-specific sounds.
- `vehicles/bus/` — bus and heavy diesel vehicle sounds.
- `vehicles/motorcycle/` — motorcycle engines and movement.
- `vehicles/tank/` — tank engines, tracks and heavy vehicle movement.

## File conventions

Use lowercase snake_case names and retain the original downloaded file extension.
Do not overwrite an existing asset without checking its source and license.
For each imported asset, record its source URL and license in the catalog or an adjacent
asset note. Only bundle reviewed local files into game builds; runtime playback must not
depend on an external download.

## Initial target set

- `weapons/assault_rifle_burst.mp3`
- `impacts/car_collision.mp3`
- `vehicles/car/car_engine_start.mp3`
- `vehicles/bus/bus_engine_accelerate.mp3`
- `vehicles/motorcycle/motorcycle_engine_idle.mp3`
- `vehicles/tank/tank_engine_idle.mp3`
