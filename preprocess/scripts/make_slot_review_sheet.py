"""Manual review page (HTML) for phrases where any LLM's majority answer differs from the rule-based slot words.

  python -I scripts/make_slot_review_sheet.py reports/llm_slot_matching/<run-dir> [...] \
      --out annotations/manual_slot_review/review.html

Option A = the current labels in phrase_spans.json (rules + manual decisions); B, C, ... = distinct LLM answers, with the models that gave them.
"""
import argparse
import json
import sys
from collections import Counter
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = Path(__file__).with_name("slot_review_template.html")
sys.path.insert(0, str(ROOT / "src"))
from aaft_prep.annotate import SLOTS  # noqa: E402
from aaft_prep.llm_match import majority  # noqa: E402

SHORT = {"gpt-5.4-2026-03-05": "gpt-5.4", "gpt-4.1-2025-04-14": "gpt-4.1",
         "deepseek-v4-pro": "ds-v4-pro", "deepseek-flash": "ds-flash"}


def model_name(run_dir: Path) -> str:
    model = json.loads((run_dir / "run_config.json").read_text(encoding="utf-8"))["request_params"]["model"]
    return SHORT.get(model, model)


def load_runs(run_dir: Path) -> dict[str, list]:
    n = json.loads((run_dir / "run_config.json").read_text(encoding="utf-8"))["runs"]
    by: dict[str, list] = {}
    for line in (run_dir / "raw.jsonl").read_text(encoding="utf-8").splitlines():
        r = json.loads(line)
        if r["parsed"] is not None and r["run"] < n:
            by.setdefault(r["phrase"], [None] * n)[r["run"]] = r["parsed"]
    return by


def key(spans: dict, labels: dict) -> str:
    """Canonical answer on labeled slots only (unlabeled slots are ignored in the comparison)."""
    return json.dumps({s: sorted(spans.get(s, [])) for s in SLOTS if labels[s] != "none"}, sort_keys=True)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("run_dirs", type=Path, nargs="+")
    ap.add_argument("--phrase-spans", type=Path, default=ROOT / "annotations/phrase_spans.json")
    ap.add_argument("--metadata", type=Path, default=ROOT / "data/interim/full/metadata.csv")
    ap.add_argument("--out", type=Path, default=ROOT / "annotations/manual_slot_review/review.html")
    args = ap.parse_args()

    rules = json.loads(args.phrase_spans.read_text(encoding="utf-8"))
    nrec = pd.read_csv(args.metadata, usecols=["norm"]).norm.value_counts().to_dict()
    models = {model_name(d): load_runs(d) for d in args.run_dirs}

    items = []
    for phrase, a in rules.items():
        labels = a["labels"]
        rule_key = key(a["spans"], labels)
        options = {rule_key: (a["spans"], ["current labels"])}
        for name, runs in models.items():
            answers = runs.get(phrase, [])
            m, share = majority(answers)
            if m is not None:
                tag = name if share == 1 else f"{name} ({round(share * len(answers))}/{len(answers)})"
                options.setdefault(key(m, labels), (m, []))[1].append(tag)
            else:  # no majority: list every variant this model gave
                for k, c in Counter(key(x, labels) for x in answers if x).items():
                    options.setdefault(k, (json.loads(k), []))[1].append(f"{name} ({c}/{len(answers)}, no majority)")
        if len(options) == 1:
            continue
        items.append({"phrase": phrase, "labels": labels, "tokens": a["tokens"], "confidence": a["confidence"],
                      "recordings": nrec.get(phrase, 0), "n_models": len(models),
                      "agree": sum(not t.endswith("no majority)") for t in options[rule_key][1]) - 1,
                      "options": [{"letter": letter, "spans": {s: sp.get(s, []) for s in SLOTS}, "by": by}
                                  for letter, (sp, by) in zip("ABCDEF", options.values())]})

    items.sort(key=lambda d: (d["agree"], -d["recordings"]))
    for i, d in enumerate(items, 1):
        d["id"] = i
    data = json.dumps(items).replace("</", "<\\/")
    html = TEMPLATE.read_text(encoding="utf-8").replace("__DATA__", data).replace("__PAGE__", args.out.stem)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(html, encoding="utf-8", newline="\n")
    print(f"{len(items)} phrases, {sum(d['recordings'] for d in items)} recordings -> {args.out}")

if __name__ == "__main__":
    main()
