#!/usr/bin/env python3
"""Generate Google Translate TTS audio for every sentence in latvian_sentences.csv.

Uses gTTS, which calls the same (unofficial, undocumented) endpoint the
Google Translate website uses for its "listen" button. Free, no API key —
but not an official public API, so it can be rate-limited or changed by
Google without notice. Fine for occasional regeneration of ~200 short
sentences; not something to hammer in a tight loop.

Writes one MP3 per row into data/voices/, named by row index (000.mp3,
001.mp3, ...) so the index lines up with the DATA array embedded in
latvian_interlinear.html / latvian_morph_game.html. Already-generated files
are skipped, so re-running after an interruption or a CSV edit only fills
in what's missing.

Setup (one-time):
    python3 -m venv .venv
    .venv/bin/pip install gTTS

Run:
    .venv/bin/python3 scripts/generate_tts_gtts.py

To force-regenerate specific rows (e.g. a mispronunciation), pass their
indices and --force:
    .venv/bin/python3 scripts/generate_tts_gtts.py --only 63 --force
    .venv/bin/python3 scripts/generate_tts_gtts.py --only 63,64,70 --force
"""

import argparse
import csv
import sys
import time
from pathlib import Path

from gtts import gTTS

LANG = "lv"
REQUEST_DELAY_SECONDS = 0.5

ROOT = Path(__file__).resolve().parent.parent
CSV_PATH = ROOT / "latvian_sentences.csv"
OUT_DIR = ROOT / "data" / "voices"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--only", help="comma-separated row indices to (re)generate, e.g. 63 or 63,64,70")
    parser.add_argument("--force", action="store_true", help="regenerate even if the file already exists")
    args = parser.parse_args()
    only = {int(i) for i in args.only.split(",")} if args.only else None

    OUT_DIR.mkdir(parents=True, exist_ok=True)

    with CSV_PATH.open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    print(f"{len(rows)} sentences, gTTS lang={LANG}")

    generated = 0
    skipped = 0
    failures = []

    for i, row in enumerate(rows):
        if only is not None and i not in only:
            continue

        text = row["latvian"]
        out_path = OUT_DIR / f"{i:03d}.mp3"

        if out_path.exists() and not args.force:
            skipped += 1
            continue

        try:
            gTTS(text=text, lang=LANG).save(str(out_path))
            generated += 1
            print(f"[{i:03d}/{len(rows)-1:03d}] {text!r} -> {out_path.name} ({out_path.stat().st_size} bytes)")
        except Exception as e:
            failures.append((i, text))
            print(f"[{i:03d}/{len(rows)-1:03d}] FAILED: {text!r} -> {e}", file=sys.stderr)

        time.sleep(REQUEST_DELAY_SECONDS)

    print(f"\nDone. generated={generated} skipped={skipped} failed={len(failures)}")
    if failures:
        print("Failed rows:", [i for i, _ in failures])
        sys.exit(1)


if __name__ == "__main__":
    main()
