#!/usr/bin/env python3
"""Import a curated, game-oriented subset of the SFXMint CC0 catalog.

The upstream Hugging Face dataset embeds 294 preview samples; catalog.csv indexes
the larger SFXMint library. Audio is downloaded from the URLs in that catalog.
Files are verified against the published SHA-256 before being kept.
"""
from __future__ import annotations

import csv
import hashlib
import io
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

CATALOG_URL = "https://huggingface.co/datasets/flreey/sfxmint-cc0-sound-effects/resolve/main/catalog.csv?download=true"
SOURCE_DATASET = "https://huggingface.co/datasets/flreey/sfxmint-cc0-sound-effects"
DEFAULT_CATEGORIES = {
    "Vehicle Sounds", "Mechanical Sounds", "Footsteps", "Door Sounds",
    "Crowd Sounds", "Ambience & Nature", "Impacts & Hits",
    "UI & Notification Sounds", "Human Sounds", "Fire & Electricity",
    "Water Sounds", "Glass & Ceramic",
}
CATEGORY_DIRS = {
    "Vehicle Sounds": "vehicles",
    "Mechanical Sounds": "mechanical",
    "Footsteps": "footsteps",
    "Door Sounds": "doors",
    "Crowd Sounds": "crowds",
    "Ambience & Nature": "ambience",
    "Impacts & Hits": "impacts",
    "UI & Notification Sounds": "interface",
    "Human Sounds": "human",
    "Fire & Electricity": "effects",
    "Water Sounds": "environment",
    "Glass & Ceramic": "impacts",
}
ROOT = Path(__file__).resolve().parents[1]
AUDIO_ROOT = ROOT / "audio" / "sfxmint-cc0"

def safe_name(value: str) -> str:
    value = re.sub(r"[^a-zA-Z0-9._-]+", "-", value.strip().lower())
    return value.strip("-")[:100] or "sound"

def get_bytes(url: str, retries: int = 3) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": "PVUL-Game-Assets/1.0"})
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(request, timeout=45) as response:
                return response.read()
        except (urllib.error.URLError, TimeoutError) as exc:
            if attempt == retries - 1:
                raise
            print(f"Retry {attempt + 1}/{retries - 1}: {exc}", flush=True)
            time.sleep(2 ** attempt)
    raise RuntimeError("Download failed")

def main() -> int:
    max_files = max(1, min(int(os.getenv("MAX_FILES", "120")), 500))
    requested = {x.strip() for x in os.getenv("INCLUDE_CATEGORIES", "").split(",") if x.strip()}
    categories = requested or DEFAULT_CATEGORIES
    print(f"Fetching catalog: {CATALOG_URL}", flush=True)
    raw = get_bytes(CATALOG_URL).decode("utf-8-sig")
    reader = csv.DictReader(io.StringIO(raw))
    rows = list(reader)
    if not rows:
        raise RuntimeError("The upstream catalog is empty or its format changed.")
    required = {"id", "title", "category", "mp3_url", "mp3_sha256", "page_url"}
    missing = required - set(rows[0])
    if missing:
        raise RuntimeError(f"Unexpected catalog schema; missing columns: {sorted(missing)}")

    # Preserve source order and prioritize categories suitable for urban/action games.
    selected = [r for r in rows if r.get("category", "").strip() in categories]
    selected.sort(key=lambda r: (
        0 if r.get("category") == "Vehicle Sounds" else
        1 if r.get("category") in {"Mechanical Sounds", "Impacts & Hits"} else
        2 if r.get("category") in {"Footsteps", "Door Sounds", "Crowd Sounds"} else 3,
        r.get("id", "")
    ))

    AUDIO_ROOT.mkdir(parents=True, exist_ok=True)
    catalog_dir = ROOT / "catalog"
    catalog_dir.mkdir(exist_ok=True)
    imported = []
    skipped = 0
    failed = []

    for row in selected:
        if len(imported) >= max_files:
            break
        sound_id = safe_name(row.get("id", ""))
        category = row.get("category", "").strip()
        folder = CATEGORY_DIRS.get(category, safe_name(category))
        target_dir = AUDIO_ROOT / folder
        target_dir.mkdir(parents=True, exist_ok=True)
        target = target_dir / f"{sound_id}.mp3"
        if target.exists():
            skipped += 1
            continue
        url = row.get("mp3_url", "").strip()
        expected = row.get("mp3_sha256", "").strip().lower()
        if not url or not expected:
            failed.append(f"{sound_id}: missing MP3 URL or checksum")
            continue
        try:
            payload = get_bytes(url)
            actual = hashlib.sha256(payload).hexdigest()
            if actual != expected:
                raise ValueError(f"SHA-256 mismatch (expected {expected}, got {actual})")
            if not payload.startswith(b"ID3") and not payload.startswith(b"\xff\xfb") and not payload.startswith(b"\xff\xf3") and not payload.startswith(b"\xff\xf2"):
                raise ValueError("Downloaded content does not look like an MP3 file")
            target.write_bytes(payload)
            imported.append({
                "id": row.get("id", ""),
                "title": row.get("title", ""),
                "category": category,
                "description": row.get("description", ""),
                "duration_s": row.get("duration_s", ""),
                "loopable": row.get("loopable", ""),
                "file": target.relative_to(ROOT).as_posix(),
                "page_url": row.get("page_url", ""),
                "source_dataset": SOURCE_DATASET,
                "license": "CC0-1.0 (upstream dataset declaration)",
                "sha256": actual,
            })
            print(f"Imported {len(imported)}/{max_files}: {target.relative_to(ROOT)}", flush=True)
            time.sleep(0.35)
        except Exception as exc:
            failed.append(f"{sound_id}: {exc}")
            print(f"FAILED {sound_id}: {exc}", file=sys.stderr, flush=True)

    index_path = catalog_dir / "sfxmint-imported.csv"
    existing = {}
    if index_path.exists():
        with index_path.open(encoding="utf-8", newline="") as handle:
            for item in csv.DictReader(handle):
                existing[item["id"]] = item
    for item in imported:
        existing[item["id"]] = item
    columns = ["id", "title", "category", "description", "duration_s", "loopable", "file", "page_url", "source_dataset", "license", "sha256"]
    with index_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        writer.writerows(existing[key] for key in sorted(existing))

    report = [
        "# SFXMint import report",
        "",
        f"- Imported this run: {len(imported)}",
        f"- Already present and skipped: {skipped}",
        f"- Download/checksum failures: {len(failed)}",
        f"- Upstream catalog rows: {len(rows)}",
        f"- Selected categories: {', '.join(sorted(categories))}",
        f"- Dataset: {SOURCE_DATASET}",
        "- License declared by upstream dataset: CC0-1.0",
        "- All imported MP3 files are checked against the upstream SHA-256.",
        "",
    ]
    if failed:
        report += ["## Failed items", ""] + [f"- {item}" for item in failed]
    (catalog_dir / "LAST_IMPORT.md").write_text("\n".join(report), encoding="utf-8")
    print("\n".join(report), flush=True)
    return 0 if imported or skipped else (1 if failed else 0)

if __name__ == "__main__":
    raise SystemExit(main())
