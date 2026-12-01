"""Automatic QC summary and manual-inspection pack for an AAFT manifest."""
import html
import json
import shutil
from collections import Counter
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd
import soundfile as sf

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from praatio import textgrid  # noqa: E402

from .annotate import SLOTS  # noqa: E402
from .manifest import UNRELIABLE, load_manifest  # noqa: E402

SLOT_COLOR = {"action": "#e4572e", "object": "#2e86ab", "location": "#59a96a"}


def _suspicion(rec: dict) -> tuple:
    q = rec["qc"]
    return (-len(q["flags"]), q.get("speech_log_likelihood") or 0.0)


def run_qc(manifest: Path, report_dir: Path, work: Path, fsc_root: Path, qc_cfg: dict) -> None:
    recs = load_manifest(manifest)
    report_dir.mkdir(parents=True, exist_ok=True)
    write_summary(recs, report_dir / "summary.md", work)
    flat = pd.DataFrame([{"utt_id": r["utt_id"], "speaker_id": r["speaker_id"],
                          "transcription": r["transcription"], "flags": ";".join(r["qc"]["flags"]),
                          **{k: v for k, v in r["qc"].items() if k != "flags"}} for r in recs])
    flat.to_csv(report_dir / "per_recording_qc.csv", index=False)
    build_manual_pack(recs, work / "manual_pack", fsc_root, qc_cfg)
    print(f"[qc] summary -> {report_dir / 'summary.md'}; manual pack -> {work / 'manual_pack'}")


def write_summary(recs: list[dict], path: Path, work: Path) -> None:
    n = len(recs)
    flags = Counter(f for r in recs for f in r["qc"]["flags"])
    usable = [r for r in recs if not UNRELIABLE & set(r["qc"]["flags"])]
    clean = [r for r in recs if not r["qc"]["flags"]]
    timing = json.loads((work / "timing.json").read_text()) if (work / "timing.json").exists() else {}

    L = [f"# Alignment QC summary — {path.parent.name}", "",
         f"- recordings: **{n}**",
         f"- reliable targets (aligned, words match, no audio dropout): **{len(usable)} ({len(usable) / n:.1%})**",
         f"- no QC flag at all: **{len(clean)} ({len(clean) / n:.1%})**"]
    if timing:
        L.append(f"- MFA validate+align wall time: {timing['align_seconds']} s")
    L += ["", "## Flag counts", "", "| flag | recordings | rate |", "|---|---:|---:|"]
    L += [f"| {f} | {c} | {c / n:.1%} |" for f, c in flags.most_common()] or ["| (none) | 0 | 0% |"]

    L += ["", "## Attention-target coverage", "",
          "| slot | labeled (not none) | with target | mean span (s) | mean fraction of clip |",
          "|---|---:|---:|---:|---:|"]
    for s in SLOTS:
        lab = [r for r in usable if r["labels"][s] != "none"]
        tgt = [r for r in lab if r["attention_targets"][s]]
        span = [sum(e - b for b, e in r["attention_targets"][s]) for r in tgt]
        frac = [sp / r["duration"] for sp, r in zip(span, tgt)]
        L.append(f"| {s} | {len(lab)} | {len(tgt)} | {np.mean(span) if span else 0:.3f} | "
                 f"{np.mean(frac) if frac else 0:.3f} |")

    metric_keys = ["speech_log_likelihood", "phone_duration_deviation", "snr", "speech_ratio",
                   "lead_sil", "trail_sil", "min_target_word_dur", "min_target_phone_dur", "internal_zero_s",
                   "max_internal_zero_s"]
    m = pd.DataFrame([r["qc"] for r in recs])
    L += ["", "## Metric distributions", "", "| metric | p5 | p25 | median | p75 | p95 |",
          "|---|---:|---:|---:|---:|---:|"]
    for k in metric_keys:
        if k in m and m[k].notna().any():
            q = m[k].dropna().quantile([.05, .25, .5, .75, .95]).round(3).tolist()
            L.append(f"| {k} | " + " | ".join(map(str, q)) + " |")

    flagged = sorted([r for r in recs if r["qc"]["flags"]], key=_suspicion)
    L += ["", "## Flagged recordings", "", "| utt_id | phrase | flags | speech LL |", "|---|---|---|---:|"]
    L += [f"| {r['utt_id']} | {r['transcription']} | {', '.join(r['qc']['flags'])} | "
          f"{r['qc'].get('speech_log_likelihood')} |" for r in flagged]
    path.write_text("\n".join(L) + "\n", encoding="utf-8")


def pick_manual(recs: list[dict], n_random: int, n_susp: int, seed: int) -> list[tuple[str, dict]]:
    susp = sorted(recs, key=_suspicion)[:n_susp]
    ids = {r["utt_id"] for r in susp}
    rest = [r for r in recs if r["utt_id"] not in ids]
    rng = np.random.default_rng(seed)
    rand = [rest[i] for i in rng.choice(len(rest), size=min(n_random, len(rest)), replace=False)]
    return [("random", r) for r in rand] + [("suspicious", r) for r in susp]


def build_manual_pack(recs: list[dict], out: Path, fsc_root: Path, cfg: dict) -> None:
    if out.exists():
        shutil.rmtree(out)
    (out / "media").mkdir(parents=True)
    picked = pick_manual(recs, cfg["manual_n_random"], cfg["manual_n_suspicious"], cfg["seed"])
    sheet, cards = [], []
    for why, r in picked:
        uid = r["utt_id"]
        wav_src = fsc_root / r["audio_path"]
        shutil.copy2(wav_src, out / "media" / f"{uid}.wav")
        _plot(r, wav_src, out / "media" / f"{uid}.png")
        _textgrid(r, out / "media" / f"{uid}.TextGrid")
        for s in SLOTS:
            for b, e in r["attention_targets"][s]:
                words = " ".join(w["word"] for w in r["word_alignments"]
                                 if s in w["slots"] and b - 1e-3 <= w["start"] and w["end"] <= e + 1e-3)
                sheet.append({"utt_id": uid, "sample": why, "slot": s, "words": words,
                              "start": b, "end": e, "rating": "", "comment": ""})
        cards.append(_card(r, why))
    pd.DataFrame(sheet).to_csv(out / "rating_sheet.csv", index=False)
    (out / "index.html").write_text(_page(cards), encoding="utf-8")


def _plot(r: dict, wav: Path, png: Path) -> None:
    y, sr = sf.read(str(wav))
    if y.ndim > 1:
        y = y.mean(axis=1)
    fig, ax = plt.subplots(figsize=(11, 3.2), dpi=90)
    ax.specgram(y, NFFT=400, Fs=sr, noverlap=240, cmap="magma")
    ax.set_ylim(0, 8000)
    for w in r["word_alignments"]:
        s, e = w["start"], w["end"]
        ax.axvline(s, color="white", lw=0.8, alpha=0.8)
        ax.axvline(e, color="white", lw=0.8, alpha=0.8, ls=":")
        ax.text((s + e) / 2, 7400, w["word"], color="white", ha="center", fontsize=9, weight="bold")
    for k, s in enumerate(SLOTS):
        for b, e in r["attention_targets"][s]:
            ax.axvspan(b, e, ymin=0.02 + 0.06 * k, ymax=0.07 + 0.06 * k, color=SLOT_COLOR[s])
    ax.set_xlim(0, len(y) / sr)
    ax.set_xlabel("time (s)")
    ax.set_ylabel("Hz")
    fig.tight_layout()
    fig.savefig(png)
    plt.close(fig)


def _textgrid(r: dict, path: Path) -> None:
    tg = textgrid.Textgrid()
    dur = r["duration"]
    tg.addTier(textgrid.IntervalTier("words", [(w["start"], w["end"], w["word"]) for w in r["word_alignments"]], 0, dur))
    for s in SLOTS:
        ents = [(b, e, s) for b, e in r["attention_targets"][s]]
        tg.addTier(textgrid.IntervalTier(s, ents, 0, dur))
    tg.save(str(path), format="long_textgrid", includeBlankSpaces=True)


def _card(r: dict, why: str) -> str:
    uid, q = r["utt_id"], r["qc"]
    lab = " / ".join(f"{s}={r['labels'][s]}" for s in SLOTS)
    tg = "; ".join(f"<b style='color:{SLOT_COLOR[s]}'>{s}</b> {r['attention_targets'][s]}" for s in SLOTS)
    flags = ", ".join(q["flags"]) or "none"
    return (f"<section><h3>{html.escape(r['transcription'])} <small>[{why}]</small></h3>"
            f"<p><code>{uid}</code> · speaker {r['speaker_id']} · {lab}<br>"
            f"targets: {tg}<br>flags: {html.escape(flags)} · speech LL {q.get('speech_log_likelihood')}</p>"
            f"<img src='media/{uid}.png'><br><audio controls preload='none' src='media/{uid}.wav'></audio>"
            f"</section>")


def _page(cards: list[str]) -> str:
    legend = " ".join(f"<span style='color:{c}'>■ {s}</span>" for s, c in SLOT_COLOR.items())
    return ("<!doctype html><meta charset='utf-8'><title>Alignment inspection</title>"
            "<style>body{font-family:sans-serif;max-width:1050px;margin:auto;padding:16px}"
            "section{border-bottom:1px solid #ccc;padding:8px 0}img{max-width:100%}</style>"
            "<h1>Manual alignment inspection</h1>"
            f"<p>Solid white = word start, dotted = word end. Coloured bars = attention targets: {legend}.<br>"
            "Rate each target span in <code>rating_sheet.csv</code>: <b>good</b> (boundaries within ~20 ms), "
            "<b>minor</b> (off by &lt;50 ms or clips a phone edge), <b>wrong</b> (misses or covers the "
            "wrong word). TextGrids in <code>media/</code> open in Praat alongside the WAV.</p>"
            + "\n".join(cards))
