"""LLM phrase -> slot-word matching: prompt messages, response parsing, agreement stats."""
import hashlib
import json
from collections import Counter
from pathlib import Path

import yaml

from .annotate import SLOTS


def load_prompt(path: Path) -> dict:
    text = Path(path).read_text(encoding="utf-8")
    p = yaml.safe_load(text)
    p["sha256"] = hashlib.sha256(text.encode("utf-8")).hexdigest()
    return p


def user_message(prompt: dict, tokens: list[str], labels: dict) -> str:
    toks = " ".join(f"{i}:{w}" for i, w in enumerate(tokens))
    return prompt["user_template"].format(tokens=toks, **{s: labels[s] for s in SLOTS}).strip()


def examples(prompt: dict) -> list[dict]:
    """Worked examples: `examples` (v2+, few-shot) or the single `example` (v1, one-shot)."""
    return prompt.get("examples") or [prompt["example"]]


def build_messages(prompt: dict, tokens: list[str], labels: dict) -> list[dict]:
    msgs = [{"role": "system", "content": prompt["system"].strip()}]
    for ex in examples(prompt):
        msgs.append({"role": "user", "content": user_message(prompt, [str(t) for t in ex["tokens"]], ex["labels"])})
        msgs.append({"role": "assistant", "content": json.dumps({s: list(ex["answer"][s]) for s in SLOTS})})
    msgs.append({"role": "user", "content": user_message(prompt, tokens, labels)})
    return msgs


def parse_answer(content: str | None, n_tokens: int) -> tuple[dict | None, str | None]:
    """Response text -> ({slot: sorted unique indices}, None) or (None, error)."""
    if not content:
        return None, "empty response"
    s = content.strip()
    if s.startswith("```"):  # tolerate a fenced block
        s = s.strip("`").removeprefix("json").strip()
    try:
        obj = json.loads(s)
    except json.JSONDecodeError as e:
        return None, f"invalid JSON: {e}"
    if not isinstance(obj, dict) or set(SLOTS) - set(obj):
        return None, "missing slot keys"
    out = {}
    for slot in SLOTS:
        v = obj[slot]
        if not isinstance(v, list) or not all(isinstance(i, int) and not isinstance(i, bool) for i in v):
            return None, f"{slot}: not a list of integers"
        if any(i < 0 or i >= n_tokens for i in v):
            return None, f"{slot}: index out of range"
        out[slot] = sorted(set(v))
    return out, None


def majority(answers: list[dict | None]) -> tuple[dict | None, float]:
    """Most frequent full answer across runs and its share; None if no valid answer or a tie."""
    keys = [json.dumps(a, sort_keys=True) for a in answers if a is not None]
    if not keys:
        return None, 0.0
    (top, n), *rest = Counter(keys).most_common()
    if rest and rest[0][1] == n:
        return None, n / len(answers)
    return json.loads(top), n / len(answers)


def cohen_kappa(a: list[int], b: list[int]) -> float:
    """Cohen's kappa for two binary label sequences."""
    n = len(a)
    if n == 0:
        return float("nan")
    po = sum(x == y for x, y in zip(a, b)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return 1.0 if pe == 1 else (po - pe) / (1 - pe)

