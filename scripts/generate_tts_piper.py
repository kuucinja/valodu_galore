#!/usr/bin/env python3
"""Generate local Piper TTS audio for every sentence in latvian_sentences.csv.

Fully offline — no API key, no per-character cost. Uses the Latvian voice
model in data/piper-voices/ (download separately, see below). Writes one WAV
per row into data/voices/, named by row index (000.wav, 001.wav, ...) so the
index lines up with the DATA array embedded in latvian_interlinear.html /
latvian_morph_game.html. Already-generated files are skipped, so re-running
after an interruption or a CSV edit only fills in what's missing.

Setup (one-time):
    python3 -m venv .venv
    .venv/bin/pip install piper-tts
    .venv/bin/python3 -m piper.download_voices --download-dir data/piper-voices lv_LV-aivars-medium

Run:
    .venv/bin/python3 scripts/generate_tts_piper.py

To force-regenerate specific rows (e.g. a mispronunciation), pass their
indices and --force:
    .venv/bin/python3 scripts/generate_tts_piper.py --only 63 --force
    .venv/bin/python3 scripts/generate_tts_piper.py --only 63,64,70 --force

To try a different voice, download it and pass --voice:
    .venv/bin/python3 -m piper.download_voices --download-dir data/piper-voices lv_LV-other-voice
    .venv/bin/python3 scripts/generate_tts_piper.py --voice data/piper-voices/lv_LV-other-voice.onnx
"""

import argparse
import csv
import sys
import wave
from pathlib import Path

from piper import PiperVoice

ROOT = Path(__file__).resolve().parent.parent
CSV_PATH = ROOT / "latvian_sentences.csv"
OUT_DIR = ROOT / "data" / "voices"
DEFAULT_VOICE = ROOT / "data" / "piper-voices" / "lv_LV-aivars-medium.onnx"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--only", help="comma-separated row indices to (re)generate, e.g. 63 or 63,64,70")
    parser.add_argument("--force", action="store_true", help="regenerate even if the file already exists")
    parser.add_argument("--voice", default=str(DEFAULT_VOICE), help="path to a Piper .onnx voice model")
    args = parser.parse_args()
    only = {int(i) for i in args.only.split(",")} if args.only else None

    voice_path = Path(args.voice)
    if not voice_path.exists():
        print(f"Voice model not found: {voice_path}", file=sys.stderr)
        print("Download it first, e.g.:", file=sys.stderr)
        print(f"  .venv/bin/python3 -m piper.download_voices --download-dir data/piper-voices lv_LV-aivars-medium", file=sys.stderr)
        sys.exit(1)

    OUT_DIR.mkdir(parents=True, exist_ok=True)

    with CSV_PATH.open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    print(f"{len(rows)} sentences, voice {voice_path.name}")
    voice = PiperVoice.load(str(voice_path))

    generated = 0
    skipped = 0
    failures = []

    for i, row in enumerate(rows):
        if only is not None and i not in only:
            continue

        text = row["latvian"]
        out_path = OUT_DIR / f"{i:03d}.wav"

        if out_path.exists() and not args.force:
            skipped += 1
            continue

        try:
            with wave.open(str(out_path), "wb") as wav_file:
                voice.synthesize_wav(text, wav_file)
            generated += 1
            print(f"[{i:03d}/{len(rows)-1:03d}] {text!r} -> {out_path.name} ({out_path.stat().st_size} bytes)")
        except Exception as e:
            failures.append((i, text))
            print(f"[{i:03d}/{len(rows)-1:03d}] FAILED: {text!r} -> {e}", file=sys.stderr)

    print(f"\nDone. generated={generated} skipped={skipped} failed={len(failures)}")
    if failures:
        print("Failed rows:", [i for i, _ in failures])
        sys.exit(1)


if __name__ == "__main__":
    main()
