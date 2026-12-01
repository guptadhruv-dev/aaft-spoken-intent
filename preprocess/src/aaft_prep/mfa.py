"""MFA corpus preparation, dictionary merging, invocation and output parsing."""
import json
import os
import shutil
import subprocess
from pathlib import Path

import pandas as pd


def mfa_root() -> Path:
    return Path(os.environ.get("MFA_ROOT_DIR", Path.home() / "Documents" / "MFA"))


def build_corpus(df: pd.DataFrame, fsc_root: Path, corpus_dir: Path) -> None:
    """<corpus>/<speaker>/<utt>.wav (hardlink, copy fallback) + .lab with normalized tokens."""
    if corpus_dir.exists():
        shutil.rmtree(corpus_dir)
    for r in df.itertuples():
        spk_dir = corpus_dir / r.speaker_id
        spk_dir.mkdir(parents=True, exist_ok=True)
        src, dst = fsc_root / r.path, spk_dir / f"{r.utt_id}.wav"
        try:
            os.link(src, dst)
        except OSError:
            shutil.copy2(src, dst)
        (spk_dir / f"{r.utt_id}.lab").write_text(r.norm + "\n", encoding="utf-8")


def merge_dictionary(base_name: str, custom: Path, out: Path) -> Path:
    base = mfa_root() / "pretrained_models" / "dictionary" / f"{base_name}.dict"
    if not base.exists():
        raise FileNotFoundError(f"{base} missing; run `mfa model download dictionary {base_name}`")
    out.parent.mkdir(parents=True, exist_ok=True)
    text = base.read_text(encoding="utf-8").rstrip("\n") + "\n"
    if custom.exists():
        text += custom.read_text(encoding="utf-8")
    out.write_text(text, encoding="utf-8")
    return out


def run(args: list[str], log: Path) -> None:
    log.parent.mkdir(parents=True, exist_ok=True)
    exe = shutil.which("mfa")
    if exe is None:
        raise FileNotFoundError("mfa executable not found in the conda env")
    print("$ mfa", " ".join(args))
    with open(log, "w", encoding="utf-8") as f:
        proc = subprocess.run([exe, *args], stdout=f, stderr=subprocess.STDOUT, text=True)
    if proc.returncode:
        raise RuntimeError(f"mfa {args[0]} failed (exit {proc.returncode}); see {log}")


def read_alignment(json_path: Path) -> tuple[list[dict], list[dict]]:
    """Return (words, phones) as lists of {start, end, label}, excluding silence/empty intervals."""
    data = json.loads(json_path.read_text(encoding="utf-8"))
    tiers = data["tiers"]
    # single speaker per file: tier names are "words"/"phones" or "<spk> - words"
    def tier(kind):
        name = next(k for k in tiers if k == kind or k.endswith(f" - {kind}"))
        return [{"start": round(s, 4), "end": round(e, 4), "label": lab}
                for s, e, lab in tiers[name]["entries"] if lab not in ("", "<eps>", "sil", "sp", "spn")]
    return tier("words"), tier("phones")
