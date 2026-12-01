"""Combine metadata, phrase spans and MFA word timings into the AAFT JSONL manifest."""
import json
from pathlib import Path

import numpy as np
import pandas as pd
import soundfile as sf

from . import mfa
from .annotate import SLOTS

MERGE_GAP = 0.10  # s; consecutive target words closer than this become one interval
SPLIT_COLS = ("split_original", "split_mase_unseen", "split_mase_challenge")
UNRELIABLE = {"align_failed", "word_mismatch", "audio_dropout"}


def load_manifest(path: Path) -> list[dict]:
    return [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line]


def slot_intervals(word_idx: list[int], words: list[dict]) -> list[list[float]]:
    """Word indices -> [[start, end], ...], merging adjacent words with small gaps."""
    out: list[list[float]] = []
    prev = None
    for i in sorted(word_idx):
        s, e = words[i]["start"], words[i]["end"]
        if out and prev == i - 1 and s - out[-1][1] <= MERGE_GAP:
            out[-1][1] = e
        else:
            out.append([s, e])
        prev = i
    return [[round(s, 3), round(e, 3)] for s, e in out]


def silence_intervals(words: list[dict], duration: float, min_dur: float = 0.01) -> list[list[float]]:
    """Leading, between-word and trailing non-speech (complement of the aligned words)."""
    out, t = [], 0.0
    for w in words:
        if w["start"] - t >= min_dur:
            out.append([round(t, 3), round(w["start"], 3)])
        t = max(t, w["end"])
    if duration - t >= min_dur:
        out.append([round(t, 3), round(duration, 3)])
    return out


def word_alignments(words: list[dict], spans: dict | None) -> list[dict]:
    """Per-word timings with the slot(s) each word is a target for (empty = function word)."""
    return [{"index": i, "word": w["label"], "start": round(w["start"], 3), "end": round(w["end"], 3),
             "slots": [s for s in SLOTS if spans and i in spans[s]]}
            for i, w in enumerate(words)]


def zero_runs(wav: Path, min_dur: float = 0.03) -> tuple[list[tuple[float, float]], float]:
    """Runs of exact digital zeros (noise gate / dropouts) >= min_dur, in seconds, and clip duration."""
    y, sr = sf.read(str(wav))
    if y.ndim > 1:
        y = y.mean(axis=1)
    d = np.diff(np.concatenate([[0], (y == 0).astype(np.int8), [0]]))
    starts, ends = np.where(d == 1)[0], np.where(d == -1)[0]
    runs = [(s / sr, e / sr) for s, e in zip(starts, ends) if (e - s) >= min_dur * sr]
    return runs, len(y) / sr


def _overlap(a: tuple, b: list) -> float:
    return max(0.0, min(a[1], b[1]) - max(a[0], b[0]))


def _phones_in(word: dict, phones: list[dict]) -> list[dict]:
    return [p for p in phones if p["start"] >= word["start"] - 1e-4 and p["end"] <= word["end"] + 1e-4]


def build_manifest(meta: pd.DataFrame, spans: dict, align_dir: Path, fsc_root: Path,
                   out_jsonl: Path, qc: dict) -> list[dict]:
    analysis_path = align_dir / "alignment_analysis.csv"
    analysis = (pd.read_csv(analysis_path).set_index("file") if analysis_path.exists() else pd.DataFrame())
    records = []
    for r in meta.itertuples():
        ann = spans[r.norm]
        flags: list[str] = []
        jpath = align_dir / r.speaker_id / f"{r.utt_id}.json"
        words = phones = []
        duration = None
        if jpath.exists():
            words, phones = mfa.read_alignment(jpath)
            duration = json.loads(jpath.read_text(encoding="utf-8"))["end"]
        else:
            flags.append("align_failed")
        zruns, clip_dur = zero_runs(fsc_root / r.path)
        if duration is None:
            duration = clip_dur

        aligned_ok = bool(words) and [w["label"] for w in words] == ann["tokens"]
        if words and not aligned_ok:
            flags.append("word_mismatch")

        targets = {s: [] for s in SLOTS}
        if aligned_ok:
            targets = {s: slot_intervals(ann["spans"][s], words) for s in SLOTS}
        for s in SLOTS:
            if r._asdict()[s] != "none" and not targets[s] and aligned_ok:
                flags.append(f"no_target_{s}")

        metrics = {}
        if words:
            durs = [w["end"] - w["start"] for w in words]
            # duration checks on target words only; function words sit at MFA's 30 ms/phone floor
            tgt = sorted({i for s in SLOTS for i in ann["spans"][s]}) if aligned_ok else []
            t_durs = [durs[i] for i in tgt]
            t_phone = [durs[i] / max(1, len(_phones_in(words[i], phones))) for i in tgt]
            metrics = {
                "lead_sil": round(words[0]["start"], 3),
                "trail_sil": round(duration - words[-1]["end"], 3),
                "speech_ratio": round(sum(durs) / duration, 3),
                "min_target_word_dur": round(min(t_durs), 3) if t_durs else None,
                "min_target_phone_dur": round(min(t_phone), 3) if t_phone else None,
            }
            if t_durs and metrics["min_target_word_dur"] < qc["min_word_dur"]:
                flags.append("short_target_word")
            if t_phone and metrics["min_target_phone_dur"] <= qc["min_phone_dur"]:
                flags.append("target_phones_at_floor")
            if metrics["lead_sil"] > qc["max_lead_sil"]:
                flags.append("long_lead_sil")
            if metrics["trail_sil"] > qc["max_trail_sil"]:
                flags.append("long_trail_sil")
            if metrics["speech_ratio"] < qc["min_speech_ratio"]:
                flags.append("low_speech_ratio")
        internal = [z for z in zruns if z[0] > 0 and z[1] < clip_dur - 1e-3]
        metrics["internal_zero_s"] = round(sum(e - s for s, e in internal), 3)
        metrics["max_internal_zero_s"] = round(max((e - s for s, e in internal), default=0.0), 3)
        # ~1 s digital-zero dropouts cut out speech; words aligned around them are unreliable
        if metrics["max_internal_zero_s"] >= qc["dropout_min_s"]:
            flags.append("audio_dropout")
        if any(_overlap(z, iv) >= qc["min_word_dur"] for z in zruns
               for ivs in targets.values() for iv in ivs):
            flags.append("digital_zero_in_target")
        if r.utt_id in analysis.index:
            a = analysis.loc[r.utt_id]
            for k in ("speech_log_likelihood", "phone_duration_deviation", "snr"):
                v = a.get(k)
                metrics[k] = None if pd.isna(v) else round(float(v), 3)

        records.append({
            "audio_path": r.path,
            "utt_id": r.utt_id,
            "speaker_id": r.speaker_id,
            "transcription": r.norm,
            "transcription_raw": r.transcription,
            "labels": {s: r._asdict()[s] for s in SLOTS},
            "attention_targets": targets,
            "word_alignments": word_alignments(words, ann["spans"] if aligned_ok else None),
            "silence": silence_intervals(words, duration) if words else [],
            "duration": round(duration, 3),
            "splits": {c.removeprefix("split_"): getattr(r, c) for c in SPLIT_COLS if hasattr(r, c)},
            "annotation_confidence": ann["confidence"],
            "qc": {"flags": flags, "targets_reliable": not (UNRELIABLE & set(flags)), **metrics},
        })

    _flag_duration_outliers(records, qc["word_dur_robust_z"])
    out_jsonl.parent.mkdir(parents=True, exist_ok=True)
    with open(out_jsonl, "w", encoding="utf-8") as f:
        for rec in records:
            f.write(json.dumps(rec) + "\n")
    print(f"[build] {len(records)} records -> {out_jsonl}")
    return records


def _flag_duration_outliers(records: list[dict], z_thresh: float, min_count: int = 10) -> None:
    """Flag recordings whose word duration is a robust-z outlier vs. the same word elsewhere."""
    rows = [(i, w["word"], w["end"] - w["start"]) for i, rec in enumerate(records) for w in rec["word_alignments"]]
    if not rows:
        return
    df = pd.DataFrame(rows, columns=["rec", "word", "dur"])
    g = df.groupby("word").dur
    med, n = g.transform("median"), g.transform("size")
    mad = g.transform(lambda x: np.median(np.abs(x - np.median(x)))) * 1.4826
    df["z"] = (df.dur - med) / mad.clip(lower=0.02)
    bad = df[(n >= min_count) & (df.z.abs() > z_thresh)]
    for i, sub in bad.groupby("rec"):
        records[i]["qc"]["flags"].append("word_dur_outlier")
        records[i]["qc"]["dur_outlier_words"] = sorted(set(sub.word))
