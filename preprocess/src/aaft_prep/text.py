"""Transcript normalization. MFA gets exactly these tokens, so aligned word i == annotation index i."""
import re

_APOSTROPHES = str.maketrans({"’": "'", "‘": "'", "`": "'"})
_NON_WORD = re.compile(r"[^a-z' ]+")


def normalize(text: str) -> str:
    t = text.lower().translate(_APOSTROPHES)
    t = _NON_WORD.sub(" ", t)
    return " ".join(t.split())


def tokenize(text: str) -> list[str]:
    return normalize(text).split()
