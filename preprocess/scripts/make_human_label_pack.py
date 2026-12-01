"""Blind Praat labeling pack: WAV + TextGrid with an empty 'words' tier (no MFA timings, to avoid anchoring).

  python -I scripts/make_human_label_pack.py data/processed/fsc_aaft_full.jsonl \
      data/raw/fluent_speech_commands_dataset annotations/human_alignment --n 10 [--include <utt_id> ...]
"""
import argparse
import random
import shutil
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from aaft_prep.manifest import load_manifest  # noqa: E402
from praatio import textgrid  # noqa: E402

INSTRUCTIONS = """# Human word-boundary labels (Praat)

Purpose: measure human vs. MFA vs. MMS agreement on word boundaries.

For each `<utt_id>.TextGrid` (open together with `<utt_id>.wav` in Praat:
select both -> *View & Edit*):

1. The `transcript` tier shows the expected words. The `words` tier is empty.
2. In `words`, add boundaries (click on the tier line, Enter) around **every** spoken
   word and type the word into its interval, spelled exactly as in `transcript`
   (lowercase, apostrophes kept: `it's`, `phone's`). Leave pauses/silence as empty intervals.
   Audible sound that is not a transcript word (mumble, filler "um", false start, cough,
   breath, laugh, background noise) gets its own interval labeled `<x>`. If a transcript word
   is just mispronounced or garbled, still label it as that word.
3. Put boundaries where the word acoustically starts/ends (onset of frication/burst/voicing;
   end of audible energy). Use the spectrogram, zoom in (Ctrl+I) and listen to selections.
4. If a word cannot be separated from its neighbour (e.g. coarticulation), place the boundary
   at your best estimate and add a note in `notes.csv`.
5. Save (Ctrl+S) over the same file. Don't rename files.

Also note in `notes.csv` the time spent per file, so we can estimate cost of more labels.
Words that are attention targets are listed in `pack.csv` (`targets` column) — these matter most.
"""


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("manifest", type=Path)
    ap.add_argument("fsc_root", type=Path)
    ap.add_argument("out_dir", type=Path)
    ap.add_argument("--n", type=int, default=10)
    ap.add_argument("--include", nargs="*", default=[])
    ap.add_argument("--seed", type=int, default=533)
    args = ap.parse_args()

    recs = [r for r in load_manifest(args.manifest)
            if r["word_alignments"] and "word_mismatch" not in r["qc"]["flags"]]
    by_id = {r["utt_id"]: r for r in recs}
    chosen = [by_id[u] for u in args.include]
    # fill: one per intent, distinct speakers, random order
    rng = random.Random(args.seed)
    rng.shuffle(recs)
    seen_int = {tuple(r["labels"].values()) for r in chosen}
    seen_spk = {r["speaker_id"] for r in chosen}
    for r in recs:
        if len(chosen) >= args.n:
            break
        key = tuple(r["labels"].values())
        if key not in seen_int and r["speaker_id"] not in seen_spk:
            chosen.append(r)
            seen_int.add(key)
            seen_spk.add(r["speaker_id"])

    out = args.out_dir
    out.mkdir(parents=True, exist_ok=True)
    rows = []
    for r in chosen:
        uid, dur = r["utt_id"], r["duration"]
        shutil.copy2(args.fsc_root / r["audio_path"], out / f"{uid}.wav")
        tg_path = out / f"{uid}.TextGrid"
        if tg_path.exists():
            print(f"keep existing {tg_path.name} (not overwriting labels)")
        else:
            tg = textgrid.Textgrid()
            tg.addTier(textgrid.IntervalTier("words", [], 0, dur))
            tg.addTier(textgrid.IntervalTier("transcript", [(0, dur, r["transcription"])], 0, dur))
            tg.save(str(tg_path), format="long_textgrid", includeBlankSpaces=True)
        tw = {s: [w["word"] for w in r["word_alignments"] if s in w["slots"]] for s in r["attention_targets"]}
        rows.append({"utt_id": uid, "speaker_id": r["speaker_id"], "transcription": r["transcription"],
                     "labels": "/".join(r["labels"].values()),
                     "targets": "; ".join(f"{s}: {' '.join(ws)}" for s, ws in tw.items() if ws),
                     "duration": dur})
    pd.DataFrame(rows).to_csv(out / "pack.csv", index=False)
    notes = out / "notes.csv"
    if not notes.exists():
        pd.DataFrame({"utt_id": [r["utt_id"] for r in rows], "annotator": "", "minutes": "",
                      "notes": ""}).to_csv(notes, index=False)
    (out / "INSTRUCTIONS.md").write_text(INSTRUCTIONS, encoding="utf-8")
    print(f"{len(rows)} files -> {out}")


if __name__ == "__main__":
    main()
