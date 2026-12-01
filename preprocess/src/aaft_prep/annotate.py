"""Phrase-level slot annotation: map each slot to word indices in the normalized phrase."""
from dataclasses import dataclass, field

from .text import tokenize

SLOTS = ("action", "object", "location")
SLOT_TAG = {"action": "A", "object": "O", "location": "L"}


@dataclass
class PhraseAnnotation:
    phrase: str                       # normalized phrase (key)
    raw: str                          # original transcription
    tokens: list[str]
    labels: dict[str, str]
    spans: dict[str, list[int]]
    confidence: str = "explicit"      # explicit | shared | pragmatic | missing
    notes: list[str] = field(default_factory=list)

    def to_json(self) -> dict:
        return {"raw": self.raw, "tokens": self.tokens, "labels": self.labels,
                "spans": self.spans, "confidence": self.confidence, "notes": self.notes}

    def render(self) -> str:
        return render(self.tokens, self.spans)


def render(tokens: list[str], spans: dict) -> str:
    """'[turn]A the [lights]O [on]A'"""
    out = []
    for i, tok in enumerate(tokens):
        tags = "+".join(SLOT_TAG[s] for s in SLOTS if i in spans.get(s, []))
        out.append(f"[{tok}]{tags}" if tags else tok)
    return " ".join(out)


def _match(tokens: list[str], cues) -> list[int]:
    cues = set(cues or ())
    return [i for i, t in enumerate(tokens) if t in cues]


def _indices_of(tokens: list[str], words: list[str], phrase: str) -> list[int]:
    idx = []
    for w in words:
        hits = [i for i, t in enumerate(tokens) if t == w]
        if len(hits) != 1:
            raise ValueError(f"override word {w!r} occurs {len(hits)}x in {phrase!r}")
        idx.append(hits[0])
    return sorted(idx)


def _heads_only(idx: list[int]) -> list[int]:
    """In a run of adjacent object words ("audio volume") keep only the last (the head noun)."""
    return [i for i in idx if i + 1 not in idx]


def annotate_phrase(raw: str, labels: dict[str, str], lexicon: dict, overrides: dict,
                    manual: dict | None = None) -> PhraseAnnotation:
    tokens = tokenize(raw)
    phrase = " ".join(tokens)
    spans: dict[str, list[int]] = {}
    notes: list[str] = []
    implicit_used = False

    # action
    act = labels["action"]
    spans["action"] = _match(tokens, lexicon["action"].get(act))

    # object
    obj = labels["object"]
    if obj == "none":
        spans["object"] = []
    else:
        o = _heads_only(_match(tokens, lexicon["object"]["explicit"].get(obj)))
        if not o:
            o = _match(tokens, lexicon["object"]["implicit"].get(obj))
            implicit_used = bool(o)
        spans["object"] = o

    # location
    loc = labels["location"]
    spans["location"] = [] if loc == "none" else _match(tokens, lexicon["location"].get(loc))

    # pragmatic overrides
    pragmatic = phrase in overrides
    for slot, words in (overrides.get(phrase) or {}).items():
        spans[slot] = _indices_of(tokens, words, phrase)
        notes.append(f"{slot}: hand-annotated (pragmatic)")

    # manual review decisions (final)
    if manual and phrase in manual:
        decision = manual[phrase]
        for slot in SLOTS:
            spans[slot] = decision["spans"][slot]
        notes.append(f"manual review ({decision['decision']})")

    # confidence + consistency notes
    missing = [s for s in SLOTS if labels[s] != "none" and not spans[s]]
    shared = sorted({i for s in SLOTS for i in spans[s]
                     if sum(i in spans[t] for t in SLOTS) > 1})
    for s in missing:
        notes.append(f"{s}={labels[s]!r} has no word span"
                     + (" (pronoun 'it')" if "it" in tokens else ""))
    if shared:
        notes.append("word(s) shared across slots: " + ", ".join(tokens[i] for i in shared))
    if implicit_used:
        notes.append(f"object={obj!r} expressed implicitly")

    if missing:
        conf = "missing"
    elif pragmatic:
        conf = "pragmatic"
    elif shared or implicit_used:
        conf = "shared"
    else:
        conf = "explicit"
    return PhraseAnnotation(phrase, raw, tokens, dict(labels), spans, conf, notes)
