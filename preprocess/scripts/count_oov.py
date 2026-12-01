"""Transcript words missing from an MFA dictionary, with and without apostrophe normalization.

  python -I scripts/count_oov.py <fsc_data_dir> <mfa_dictionary.dict> [out.csv]
"""
import re
import sys
from collections import defaultdict
from pathlib import Path

import pandas as pd


def tokenize(text: str, fix_apostrophes: bool) -> list[str]:
    t = text.lower()
    if fix_apostrophes:
        t = t.replace("’", "'").replace("‘", "'")
    t = re.sub(r"[^\w'’‘ ]", " ", t)  # drop punctuation except apostrophes
    return t.split()


def load_dict_words(path: Path) -> set[str]:
    words = set()
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                words.add(line.split(maxsplit=1)[0].split("\t")[0].lower())
    return words


def main() -> None:
    data_dir, dict_path = Path(sys.argv[1]), Path(sys.argv[2])
    out_csv = Path(sys.argv[3]) if len(sys.argv) > 3 else None
    df = pd.concat(pd.read_csv(data_dir / f"{s}_data.csv", index_col=0) for s in ("train", "valid", "test"))
    rec_per_phrase = df.transcription.value_counts()
    vocab = load_dict_words(dict_path)
    print(f"dictionary entries (word types): {len(vocab)}")

    for fix in (False, True):
        phrases_by_word = defaultdict(set)
        for phrase in rec_per_phrase.index:
            for w in tokenize(phrase, fix):
                phrases_by_word[w].add(phrase)
        oov = {w: p for w, p in phrases_by_word.items() if w not in vocab}
        oov_phrases = set().union(*oov.values()) if oov else set()
        print(f"\n--- apostrophe normalization: {fix} ---")
        print(f"transcript vocabulary: {len(phrases_by_word)} word types")
        print(f"OOV word types: {len(oov)}")
        print(f"phrases with >=1 OOV: {len(oov_phrases)} / {len(rec_per_phrase)}")
        print(f"recordings affected: {int(rec_per_phrase[list(oov_phrases)].sum())} / {len(df)}")
        rows = []
        for w, ps in sorted(oov.items(), key=lambda kv: -rec_per_phrase[list(kv[1])].sum()):
            n = int(rec_per_phrase[list(ps)].sum())
            rows.append({"word": w, "n_phrases": len(ps), "n_recordings": n, "example_phrase": sorted(ps)[0]})
            print(f"  {w!r:20s} phrases={len(ps):3d} recs={n:5d}  e.g. {sorted(ps)[0]!r}")
        if fix and out_csv:
            pd.DataFrame(rows).to_csv(out_csv, index=False)


if __name__ == "__main__":
    main()
