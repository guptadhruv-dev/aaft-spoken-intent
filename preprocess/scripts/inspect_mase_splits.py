"""MASE FSC splits: sizes, speaker/utterance overlap with train, intent coverage.

  python -I scripts/inspect_mase_splits.py <mase_splits_dir> <fsc_data_dir>
"""
import sys
from pathlib import Path

import pandas as pd


def load(p: Path) -> pd.DataFrame:
    df = pd.read_csv(p)
    df = df.loc[:, ~df.columns.str.startswith("Unnamed")]
    df["norm"] = df["transcription"].str.lower().str.replace(r"[^\w' ]", "", regex=True).str.split().str.join(" ")
    df["intent"] = df["action"] + "|" + df["object"] + "|" + df["location"]
    return df


def summarize(name: str, d: Path) -> None:
    files = {f.stem: load(f) for f in sorted(d.glob("*.csv"))}
    train = files["train_data"]
    print(f"\n=== {name} ===")
    for k, df in files.items():
        line = f"{k:22s} n={len(df):6d} spk={df.speakerId.nunique():3d} phrases={df.transcription.nunique():3d} intents={df.intent.nunique():2d}"
        if k != "train_data":
            spk_ov = df.speakerId.isin(train.speakerId).mean()
            utt_ov = df.transcription.isin(train.transcription).mean()
            norm_ov = df.norm.isin(train.norm).mean()
            int_ov = df.intent.isin(train.intent).mean()
            line += f" | in-train: spk={spk_ov:.0%} utt={utt_ov:.0%} utt(norm)={norm_ov:.0%} intent={int_ov:.0%}"
        print(line)
    allpaths = pd.concat(files.values()).path
    print(f"total rows={len(allpaths)} unique paths={allpaths.nunique()}")


def main() -> None:
    mase, fsc = Path(sys.argv[1]), Path(sys.argv[2])
    orig = pd.concat(load(fsc / f"{s}_data.csv") for s in ("train", "valid", "test"))
    print(f"original FSC: {len(orig)} rows, {orig.transcription.nunique()} raw phrases, "
          f"{orig.norm.nunique()} normalized phrases")
    for sub in sorted(p for p in mase.iterdir() if p.is_dir()):
        summarize(sub.name, sub)
        allm = pd.concat(load(f) for f in sub.glob("*.csv"))
        missing = set(orig.path) - set(allm.path)
        print(f"original recordings not in this split family: {len(missing)}")


if __name__ == "__main__":
    main()
