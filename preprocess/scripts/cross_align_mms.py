"""Cross-check MFA word boundaries with torchaudio MMS_FA (CTC). Needs a PyTorch env with torchaudio >= 2.1.

  python -I scripts/cross_align_mms.py data/processed/fsc_aaft_full.jsonl \
      data/raw/fluent_speech_commands_dataset reports/qc/full --n 300 --seed 533
"""
import argparse
import random
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import soundfile as sf
import torch
import torchaudio
import torchaudio.functional as F

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from aaft_prep.manifest import load_manifest  # noqa: E402


class MMSAligner:
    def __init__(self):
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        bundle = torchaudio.pipelines.MMS_FA
        self.sr = bundle.sample_rate
        self.model = bundle.get_model(with_star=False).to(self.device).eval()
        self.dictionary = bundle.get_dict(star=None)

    def align(self, wav_path: Path, words: list[str]) -> list[tuple[float, float]]:
        """[(start_s, end_s)] per word."""
        y, sr = sf.read(str(wav_path), dtype="float32")
        wav = torch.from_numpy(y if y.ndim == 1 else y.mean(1))[None]
        if sr != self.sr:
            wav = F.resample(wav, sr, self.sr)
        with torch.inference_mode():
            emission, _ = self.model(wav.to(self.device))
        tokens = [self.dictionary[c] for w in words for c in w if c in self.dictionary]
        lens = [sum(c in self.dictionary for c in w) for w in words]
        ali, scores = F.forced_align(emission, torch.tensor([tokens], device=self.device), blank=0)
        spans = F.merge_tokens(ali[0], scores[0].exp())
        sec = wav.shape[1] / emission.shape[1] / self.sr
        out, i = [], 0
        for n in lens:
            ws = spans[i:i + n]
            i += n
            out.append((ws[0].start * sec, ws[-1].end * sec) if ws else (np.nan, np.nan))
        return out


def aligned_records(manifest: Path) -> list[dict]:
    return [r for r in load_manifest(manifest) if r["word_alignments"] and "word_mismatch" not in r["qc"]["flags"]]


def sample_by_phrase(recs: list[dict], n: int, seed: int) -> list[dict]:
    """Round-robin over phrases so many phrasings are covered."""
    if not n or len(recs) <= n:
        return recs
    recs = recs[:]
    random.Random(seed).shuffle(recs)
    by_phrase: dict[str, list] = {}
    for r in recs:
        by_phrase.setdefault(r["transcription"], []).append(r)
    out = []
    while len(out) < n:
        for q in by_phrase.values():
            if q and len(out) < n:
                out.append(q.pop())
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("manifest", type=Path)
    ap.add_argument("fsc_root", type=Path)
    ap.add_argument("out_dir", type=Path)
    ap.add_argument("--n", type=int, default=300)
    ap.add_argument("--seed", type=int, default=533)
    args = ap.parse_args()

    mms = MMSAligner()
    recs = sample_by_phrase(aligned_records(args.manifest), args.n, args.seed)
    print(f"cross-aligning {len(recs)} recordings on {mms.device}")
    rows = []
    for r in recs:
        wa = r["word_alignments"]
        for w, (xs, xe) in zip(wa, mms.align(args.fsc_root / r["audio_path"], [w["word"] for w in wa])):
            rows.append({"utt_id": r["utt_id"], "phrase": r["transcription"], "word_idx": w["index"],
                         "word": w["word"], "slots": "+".join(w["slots"]), "mfa_start": w["start"],
                         "mfa_end": w["end"], "mms_start": round(xs, 3), "mms_end": round(xe, 3),
                         "d_start": round(xs - w["start"], 3), "d_end": round(xe - w["end"], 3)})

    df = pd.DataFrame(rows)
    args.out_dir.mkdir(parents=True, exist_ok=True)
    df.to_csv(args.out_dir / "cross_align_words.csv", index=False)
    write_summary(df, len(recs), args.out_dir / "cross_align_summary.md")
    print(f"-> {args.out_dir / 'cross_align_summary.md'}")


def _stats(sub: pd.DataFrame) -> str:
    b = pd.concat([sub.d_start, sub.d_end]).dropna().abs()
    if b.empty:
        return "| – | – | – | – | – | – |"
    return (f"| {len(sub)} | {b.mean() * 1000:.0f} | {b.median() * 1000:.0f} | {(b <= .02).mean():.0%} | "
            f"{(b <= .05).mean():.0%} | {(b > .1).mean():.0%} |")


def write_summary(df: pd.DataFrame, n_rec: int, path: Path) -> None:
    head = "| group | words | mean abs Δ (ms) | median abs Δ (ms) | ≤20 ms | ≤50 ms | >100 ms |"
    L = ["# Cross-aligner agreement: MFA vs torchaudio MMS_FA", "",
         f"{n_rec} recordings, {len(df)} words. Δ = MMS − MFA boundary time; start and end boundaries pooled.",
         "MMS_FA has 20 ms frames, MFA 10 ms, so ≤20 ms is within one MMS frame.", "",
         head, "|---|---:|---:|---:|---:|---:|---:|",
         "| all words " + _stats(df), "| target words " + _stats(df[df.slots != ""]),
         "| non-target words " + _stats(df[df.slots == ""])]
    for s in ("action", "object", "location"):
        L.append(f"| {s} " + _stats(df[df.slots.str.contains(s)]))
    L += ["", "**Systematic offset** (median signed Δ, ms): "
          f"start {df.d_start.median() * 1000:+.0f}, end {df.d_end.median() * 1000:+.0f}.", "",
          "## Largest disagreements on target words", "",
          "| utt_id | phrase | word | MFA | MMS | max abs Δ (ms) |", "|---|---|---|---|---|---:|"]
    t = df[df.slots != ""].copy()
    t["m"] = t[["d_start", "d_end"]].abs().max(axis=1)
    for r in t.sort_values("m", ascending=False).head(15).itertuples():
        L.append(f"| {r.utt_id} | {r.phrase} | {r.word} | {r.mfa_start:.2f}–{r.mfa_end:.2f} | "
                 f"{r.mms_start:.2f}–{r.mms_end:.2f} | {r.m * 1000:.0f} |")
    path.write_text("\n".join(L) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
