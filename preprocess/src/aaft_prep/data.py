"""Load FSC metadata (original + MASE split membership) into one table."""
from pathlib import Path

import pandas as pd

from .text import normalize

SPLITS = ("train", "valid", "test")


def load_fsc(fsc_root: Path, mase_root: Path | None = None) -> pd.DataFrame:
    """One row per recording: path, speaker_id, transcription, norm, labels, split columns."""
    frames = []
    for s in SPLITS:
        df = pd.read_csv(fsc_root / "data" / f"{s}_data.csv", index_col=0)
        df["split_original"] = s
        frames.append(df)
    df = pd.concat(frames, ignore_index=True).rename(columns={"speakerId": "speaker_id"})
    df["utt_id"] = df.path.map(lambda p: Path(p).stem)
    df["norm"] = df.transcription.map(normalize)
    if mase_root and Path(mase_root).exists():
        for family in sorted(p for p in Path(mase_root).iterdir() if p.is_dir()):
            col = "split_mase_" + family.name.removesuffix("_splits")
            member = {}
            for f in family.glob("*.csv"):
                name = f.stem.removesuffix("_data")        # train, valid, speaker_test, utterance_test
                for p in pd.read_csv(f, usecols=["path"]).path:
                    member[p] = name
            df[col] = df.path.map(member).fillna("excluded")
    assert df.utt_id.is_unique, "utterance ids (wav stems) must be unique"
    return df
