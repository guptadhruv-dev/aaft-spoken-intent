"""Compare hand-labelled word boundaries (Praat 'words' tier) with MFA and MMS_FA. Needs the PyTorch env.

  python -I scripts/human_agreement.py annotations/human_alignment \
      data/processed/fsc_aaft_full.jsonl data/raw/fluent_speech_commands_dataset reports/human_agreement

Empty intervals (silence) and `<x>` (non-word sound) are ignored; TextGrids with an empty words tier are skipped.
"""
import argparse
import re
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from cross_align_mms import MMSAligner  # noqa: E402
from aaft_prep.annotate import SLOTS  # noqa: E402
from aaft_prep.manifest import load_manifest, slot_intervals  # noqa: E402

SKIP = {"", "<x>"}


def read_words_tier(path: Path) -> list[tuple[str, float, float]]:
    text = path.read_text(encoding="utf-8", errors="replace")
    tiers = re.split(r"\n\s*item \[\d+\]:", text)[1:]
    tier = next(t for t in tiers if re.search(r'name = "words"', t))
    ivs = re.findall(r'xmin = ([\d.eE+-]+)\s*\n\s*xmax = ([\d.eE+-]+)\s*\n\s*text = "(.*?)"\s*\n', tier, re.S)
    out = [(w.strip().lower(), float(s), float(e)) for s, e, w in ivs]
    return [(w, s, e) for w, s, e in out if w not in SKIP]


def total(ivs) -> float:
    return sum(e - s for s, e in ivs)


def inter(a, b) -> float:
    return sum(max(0.0, min(e1, e2) - max(s1, s2)) for s1, e1 in a for s2, e2 in b)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("label_dir", type=Path)
    ap.add_argument("manifest", type=Path)
    ap.add_argument("fsc_root", type=Path)
    ap.add_argument("out_dir", type=Path)
    args = ap.parse_args()

    recs = {r["utt_id"]: r for r in load_manifest(args.manifest)}
    mms = MMSAligner()
    rows, spans, unlabelled, mismatched = [], [], [], []
    for tg in sorted(args.label_dir.glob("*.TextGrid")):
        uid = tg.stem
        rec = recs[uid]
        wa = rec["word_alignments"]
        human = read_words_tier(tg)
        if not human:
            unlabelled.append(uid)
            continue
        if [w for w, _, _ in human] != [w["word"] for w in wa]:
            mismatched.append((uid, " ".join(w for w, _, _ in human), rec["transcription"]))
            continue
        xs = mms.align(args.fsc_root / rec["audio_path"], [w["word"] for w in wa])
        for w, (_, hs, he), (ms, me) in zip(wa, human, xs):
            rows.append({"utt_id": uid, "phrase": rec["transcription"], "word_idx": w["index"], "word": w["word"],
                         "slots": "+".join(w["slots"]), "human_start": round(hs, 3), "human_end": round(he, 3),
                         "mfa_start": w["start"], "mfa_end": w["end"],
                         "mms_start": round(ms, 3), "mms_end": round(me, 3)})
        # slot spans from each source's word times, same merge rule as the manifest
        src = {"human": [{"start": s, "end": e} for _, s, e in human], "mfa": wa,
               "mms": [{"start": s, "end": e} for s, e in xs]}
        for slot in SLOTS:
            idx = [w["index"] for w in wa if slot in w["slots"]]
            if not idx:
                continue
            iv = {k: slot_intervals(idx, v) for k, v in src.items()}
            for a in ("mfa", "mms"):
                i = inter(iv[a], iv["human"])
                u = total(iv[a]) + total(iv["human"]) - i
                spans.append({"utt_id": uid, "phrase": rec["transcription"], "slot": slot, "aligner": a,
                              "iou": i / u, "human_covered": i / total(iv["human"]),
                              "spill_s": total(iv[a]) - i, "missed_s": total(iv["human"]) - i})

    df, sp = pd.DataFrame(rows), pd.DataFrame(spans)
    args.out_dir.mkdir(parents=True, exist_ok=True)
    df.to_csv(args.out_dir / "words.csv", index=False)
    sp.to_csv(args.out_dir / "target_spans.csv", index=False)
    write_summary(df, sp, unlabelled, mismatched, args.out_dir / "summary.md")
    print(f"-> {args.out_dir / 'summary.md'}")


def _deltas(df: pd.DataFrame, a: str, b: str) -> tuple[pd.Series, pd.Series]:
    return df[f"{a}_start"] - df[f"{b}_start"], df[f"{a}_end"] - df[f"{b}_end"]


def _row(name: str, df: pd.DataFrame, a: str, b: str) -> str:
    ds, de = _deltas(df, a, b)
    x = pd.concat([ds, de]).dropna().abs() * 1000
    if x.empty:
        return f"| {name} | 0 | – | – | – | – | – | – | – |"
    return (f"| {name} | {len(df)} | {x.mean():.0f} | {x.median():.0f} | {(x <= 20).mean():.0%} | "
            f"{(x <= 50).mean():.0%} | {(x > 100).mean():.0%} | {ds.median() * 1000:+.0f} | {de.median() * 1000:+.0f} |")


def write_summary(df, sp, unlabelled, mismatched, path: Path) -> None:
    pairs = [("MFA vs human", "mfa", "human"), ("MMS vs human", "mms", "human"), ("MFA vs MMS", "mfa", "mms")]
    head = ["| pair | words | mean abs Δ (ms) | median abs Δ | ≤20 ms | ≤50 ms | >100 ms | "
            "median signed Δ start | end |", "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    L = ["# Human vs. MFA vs. MMS_FA word-boundary agreement", "",
         f"{df.utt_id.nunique()} hand-labelled recordings, {len(df)} words (one annotator). "
         "Δ = first − second; start and end boundaries pooled. Positive signed Δ = later than the reference.", ""]
    if unlabelled:
        L.append(f"Unlabelled (empty words tier, skipped): {', '.join(unlabelled)}")
    for uid, h, t in mismatched:
        L.append(f"Word mismatch (skipped): {uid}: human `{h}` vs transcript `{t}`")
    L += ["", "## All words", "", *head] + [_row(n, df, a, b) for n, a, b in pairs]
    tgt = df[df.slots != ""]
    L += ["", "## Target words", "", *head] + [_row(n, tgt, a, b) for n, a, b in pairs]
    if not sp.empty:
        L += ["", "## Target spans vs. human (per slot, merged intervals)", "",
              "IoU = overlap / union. Covered = share of the human span inside the aligner span. "
              "Spill / missed = aligner time outside / human time not covered.", "",
              "| aligner | slot spans | mean IoU | min IoU | mean covered | mean spill (ms) | mean missed (ms) |",
              "|---|---:|---:|---:|---:|---:|---:|"]
        for a, g in sp.groupby("aligner"):
            L.append(f"| {a.upper()} | {len(g)} | {g.iou.mean():.2f} | {g.iou.min():.2f} | "
                     f"{g.human_covered.mean():.0%} | {g.spill_s.mean() * 1000:.0f} | {g.missed_s.mean() * 1000:.0f} |")
    L += ["", "## Per word (ms; Δ vs. human)", "",
          "| utt | phrase | word | slot | human | MFA Δs / Δe | MMS Δs / Δe |", "|---|---|---|---|---|---|---|"]
    for r in df.itertuples():
        L.append(f"| {r.utt_id[:8]} | {r.phrase} | {r.word} | {r.slots or '–'} | {r.human_start:.2f}–{r.human_end:.2f} | "
                 f"{(r.mfa_start - r.human_start) * 1000:+.0f} / {(r.mfa_end - r.human_end) * 1000:+.0f} | "
                 f"{(r.mms_start - r.human_start) * 1000:+.0f} / {(r.mms_end - r.human_end) * 1000:+.0f} |")
    path.write_text("\n".join(L) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
