#!/usr/bin/env python3
"""Generate ElevenLabs TTS audio for every sentence in latvian_sentences.csv.

Reads the ElevenLabs API key from the ELEVENLABS_API_KEY environment
variable. Writes one MP3 per row into data/voices/, named by row index
(000.mp3, 001.mp3, ...) so the index lines up with the DATA array embedded
in latvian_interlinear.html / latvian_morph_game.html. Already-generated
files are skipped, so re-running after an interruption or a CSV edit only
fills in what's missing.

To force-regenerate specific rows (e.g. a mispronunciation), pass their
indices and --force:
    python3 scripts/generate_tts.py --only 63 --force
    python3 scripts/generate_tts.py --only 63,64,70 --force
"""

import argparse
import csv
import os
import sys
import time
from pathlib import Path

import requests

VOICE_ID = "jNCpDqiuL9Dy7CdSBn5P"
MODEL_ID = "eleven_multilingual_v2"
REQUEST_DELAY_SECONDS = 0.3

ROOT = Path(__file__).resolve().parent.parent
CSV_PATH = ROOT / "latvian_sentences.csv"
OUT_DIR = ROOT / "data" / "voices"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--only", help="comma-separated row indices to (re)generate, e.g. 63 or 63,64,70")
    parser.add_argument("--force", action="store_true", help="regenerate even if the file already exists")
    args = parser.parse_args()
    only = {int(i) for i in args.only.split(",")} if args.only else None

    api_key = os.environ.get("ELEVENLABS_API_KEY")
    if not api_key:
        print("ELEVENLABS_API_KEY is not set in the environment.", file=sys.stderr)
        sys.exit(1)

    OUT_DIR.mkdir(parents=True, exist_ok=True)

    with CSV_PATH.open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    print(f"{len(rows)} sentences, voice {VOICE_ID}, model {MODEL_ID}")

    failures = []
    generated = 0
    skipped = 0

    for i, row in enumerate(rows):
        if only is not None and i not in only:
            continue

        text = row["latvian"]
        out_path = OUT_DIR / f"{i:03d}.mp3"

        if out_path.exists() and not args.force:
            skipped += 1
            continue

        try:
            resp = requests.post(
                f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}",
                headers={
                    "xi-api-key": api_key,
                    "Content-Type": "application/json",
                    "Accept": "audio/mpeg",
                },
                json={
                    "text": text,
                    "model_id": MODEL_ID,
                    "voice_settings": {"stability": 0.5, "similarity_boost": 0.75},
                },
                timeout=30,
            )
            if resp.status_code != 200:
                raise RuntimeError(f"{resp.status_code} {resp.text[:200]}")
            out_path.write_bytes(resp.content)
            generated += 1
            print(f"[{i:03d}/{len(rows)-1:03d}] {text!r} -> {out_path.name} ({len(resp.content)} bytes)")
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
