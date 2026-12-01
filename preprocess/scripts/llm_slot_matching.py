"""Phrase -> slot-word matching by an LLM with a fixed one-shot prompt, repeated N times.

  python -I scripts/llm_slot_matching.py run --provider openai|deepseek --model <model-id> --runs 5 [--dry-run]
  python -I scripts/llm_slot_matching.py compare reports/llm_slot_matching/<run-dir> [<run-dir> ...]

Keys: OPENAI_API_KEY / DEEPSEEK_API_KEY. Settings go to <run-dir>/run_config.json, every response to
<run-dir>/raw.jsonl; reruns only redo missing or failed calls.
"""
import argparse
import json
import os
import sys
import threading
import time
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from aaft_prep.annotate import SLOTS, render  # noqa: E402
from aaft_prep.llm_match import build_messages, cohen_kappa, load_prompt, majority, parse_answer  # noqa: E402

PROVIDERS = {
    "openai": {"base_url": None, "key_env": "OPENAI_API_KEY"},
    "deepseek": {"base_url": "https://api.deepseek.com", "key_env": "DEEPSEEK_API_KEY"},
}


def load_phrases(path: Path) -> dict:
    spans = json.loads(path.read_text(encoding="utf-8"))
    return dict(sorted(spans.items()))


def cmd_run(args) -> None:
    prompt = load_prompt(args.prompt)
    phrases = load_phrases(args.phrase_spans)
    if args.limit:
        phrases = dict(list(phrases.items())[:args.limit])
    if args.dry_run:
        p, a = next(iter(phrases.items()))
        for m in build_messages(prompt, a["tokens"], a["labels"]):
            print(f"--- {m['role']}\n{m['content']}")
        print(f"\n{len(phrases)} phrases x {args.runs} runs = {len(phrases) * args.runs} calls")
        return

    from openai import OpenAI
    prov = PROVIDERS[args.provider]
    key = os.environ.get(prov["key_env"])
    if not key:
        sys.exit(f"set {prov['key_env']} first")
    client = OpenAI(api_key=key, base_url=prov["base_url"], max_retries=6, timeout=120)

    params: dict = {"model": args.model}
    if args.temperature is not None:
        params["temperature"] = args.temperature
    if args.seed is not None:
        params["seed"] = args.seed
    if args.json_mode:
        params["response_format"] = {"type": "json_object"}
    if args.reasoning_effort:
        params["reasoning_effort"] = args.reasoning_effort
    params["max_completion_tokens" if args.provider == "openai" else "max_tokens"] = args.max_tokens

    out = args.out or ROOT / "reports/llm_slot_matching" / \
        f"{args.provider}__{args.model.replace('/', '_')}__v{prompt['version']}"
    out.mkdir(parents=True, exist_ok=True)
    cfg = {"provider": args.provider, "base_url": prov["base_url"], "prompt_file": args.prompt.resolve().relative_to(ROOT).as_posix(),
           "prompt_version": prompt["version"], "prompt_sha256": prompt["sha256"], "runs": args.runs,
           "request_params": params, "n_phrases": len(phrases)}
    cfg_path = out / "run_config.json"
    if cfg_path.exists():
        old = json.loads(cfg_path.read_text(encoding="utf-8"))
        same = {k: old.get(k) for k in ("prompt_sha256", "request_params")} == \
            {k: cfg[k] for k in ("prompt_sha256", "request_params")}
        if not same:
            sys.exit(f"{out} was produced with a different prompt or settings; use --out for a new run dir")
    cfg_path.write_text(json.dumps(cfg, indent=2), encoding="utf-8")

    raw_path = out / "raw.jsonl"
    done = set()
    if raw_path.exists():
        for line in raw_path.read_text(encoding="utf-8").splitlines():
            r = json.loads(line)
            if r["parsed"] is not None:
                done.add((r["phrase"], r["run"]))
    todo = [(p, k) for k in range(args.runs) for p in phrases if (p, k) not in done]
    print(f"{len(todo)} calls to make ({len(done)} already done) -> {raw_path}")
    lock = threading.Lock()
    n_err = 0

    def call(job):
        nonlocal n_err
        phrase, run = job
        a = phrases[phrase]
        row = {"phrase": phrase, "run": run, "tokens": a["tokens"], "labels": a["labels"],
               "prompt_sha256": prompt["sha256"], "requested_model": args.model, "time": time.time()}
        try:
            resp = client.chat.completions.create(messages=build_messages(prompt, a["tokens"], a["labels"]), **params)
            content = resp.choices[0].message.content
            parsed, err = parse_answer(content, len(a["tokens"]))
            row.update({"served_model": resp.model, "system_fingerprint": getattr(resp, "system_fingerprint", None),
                        "finish_reason": resp.choices[0].finish_reason, "content": content,
                        "usage": resp.usage.model_dump() if resp.usage else None, "parsed": parsed, "error": err})
        except Exception as e:  # recorded and retried on the next invocation
            row.update({"content": None, "parsed": None, "error": f"{type(e).__name__}: {e}"})
        with lock:
            n_err += row["parsed"] is None
            with open(raw_path, "a", encoding="utf-8") as f:
                f.write(json.dumps(row) + "\n")

    with ThreadPoolExecutor(args.workers) as ex:
        for i, _ in enumerate(ex.map(call, todo), 1):
            if i % 100 == 0 or i == len(todo):
                print(f"  {i}/{len(todo)} (failed so far: {n_err})")
    if n_err:
        print(f"{n_err} calls failed or were unparsable; rerun the same command to retry them")


def load_run(run_dir: Path, n_runs: int | None = None) -> tuple[dict, dict]:
    cfg = json.loads((run_dir / "run_config.json").read_text(encoding="utf-8"))
    n = n_runs or cfg["runs"]
    by = defaultdict(lambda: [None] * n)
    served, fps = Counter(), Counter()
    for line in (run_dir / "raw.jsonl").read_text(encoding="utf-8").splitlines():
        r = json.loads(line)
        if r["run"] < n and r["parsed"] is not None:
            by[r["phrase"]][r["run"]] = r["parsed"]
            served[r.get("served_model")] += 1
            fps[r.get("system_fingerprint")] += 1
    cfg["served_models"], cfg["fingerprints"] = dict(served), dict(fps)
    return cfg, dict(by)


def token_vectors(rules: dict, a: dict, b: dict) -> tuple[list[int], list[int]]:
    """Binary token labels of two span sets over all labeled (phrase, slot) pairs where both answered."""
    x, y = [], []
    for p, r in rules.items():
        if a.get(p) is None or b.get(p) is None:
            continue
        for s in SLOTS:
            if r["labels"][s] != "none":
                x.extend(int(i in a[p][s]) for i in range(len(r["tokens"])))
                y.extend(int(i in b[p][s]) for i in range(len(r["tokens"])))
    return x, y


def recording_counts(meta: Path) -> dict:
    if meta.exists():
        return pd.read_csv(meta, usecols=["norm"]).norm.value_counts().to_dict()
    return {}


def cmd_compare(args) -> None:
    rules = load_phrases(args.phrase_spans)
    nrec = recording_counts(args.metadata)
    total_rec = sum(nrec.get(p, 0) for p in rules) or None
    L = ["# LLM phrase -> slot matching: agreement", "",
         "Exact match is per (phrase, slot) for slots whose label is not `none`. Token κ is Cohen's kappa over "
         "every token of those (phrase, slot) pairs (marked / not marked). Recording-weighted = share of the "
         "30,043 recordings whose phrase matches.", ""]
    majorities = {}
    for run_dir in args.run_dirs:
        cfg, runs = load_run(run_dir)
        name = f"{cfg['provider']} / {cfg['request_params']['model']}"
        n_runs = cfg["runs"]
        valid = sum(a is not None for p in rules for a in runs.get(p, [None] * n_runs))
        maj = {}
        consistent = {s: 0 for s in SLOTS}
        all_consistent, ties = 0, []
        for p in rules:
            answers = runs.get(p, [None] * n_runs)
            m, share = majority(answers)
            maj[p] = m
            if m is None:
                ties.append(p)
            if all(a is not None for a in answers):
                all_consistent += all(a == answers[0] for a in answers)
                for s in SLOTS:
                    consistent[s] += all(a[s] == answers[0][s] for a in answers)
        majorities[name] = maj

        rows, kap = [], {s: ([], []) for s in SLOTS}
        for p, a in rules.items():
            m = maj[p]
            for s in SLOTS:
                if a["labels"][s] == "none":
                    continue
                llm = m[s] if m else None
                rows.append({"phrase": p, "slot": s, "match": llm == a["spans"][s], "rec": nrec.get(p, 0)})
                if m:
                    kap[s][0].extend(int(i in a["spans"][s]) for i in range(len(a["tokens"])))
                    kap[s][1].extend(int(i in m[s]) for i in range(len(a["tokens"])))
        df = pd.DataFrame(rows)
        L += [f"## {name}", "",
              f"- prompt v{cfg['prompt_version']} (sha256 `{cfg['prompt_sha256'][:12]}`), request params "
              f"`{json.dumps(cfg['request_params'])}`",
              f"- {len(rules)} phrases × {n_runs} runs; valid responses {valid}/{len(rules) * n_runs}",
              f"- served model(s): {cfg['served_models']}; distinct system_fingerprints: "
              f"{len([f for f in cfg['fingerprints'] if f])}",
              f"- run-to-run: all {n_runs} runs identical for **{all_consistent}/{len(rules)}** phrases "
              f"({', '.join(f'{s} {consistent[s]}' for s in SLOTS)}); no majority (tie / no valid answer): {len(ties)}",
              "", "| slot | (phrase, slot) pairs | exact match vs rules | recording-weighted | token κ vs rules |",
              "|---|---:|---:|---:|---:|"]
        for s in SLOTS + ("all",):
            g = df if s == "all" else df[df.slot == s]
            k = cohen_kappa(sum((kap[x][0] for x in SLOTS), []), sum((kap[x][1] for x in SLOTS), [])) \
                if s == "all" else cohen_kappa(*kap[s])
            wr = (g.rec * g.match).sum() / g.rec.sum() if total_rec and g.rec.sum() else float("nan")
            L.append(f"| {s} | {len(g)} | {g.match.mean():.1%} | {wr:.1%} | {k:.3f} |")
        L += ["", "### Disagreements with the rules (majority answer)", "",
              "| phrase | labels | conf. | rules | LLM majority | runs agreeing |", "|---|---|---|---|---|---:|"]
        dis = []
        for p, a in rules.items():
            m = maj[p]
            labeled = [s for s in SLOTS if a["labels"][s] != "none"]
            if m is not None and all(m[s] == a["spans"][s] for s in labeled):
                continue
            share = majority(runs.get(p, [None] * n_runs))[1]
            dis.append({"phrase": p, "labels": "/".join(a["labels"].values()), "confidence": a["confidence"],
                        "rules": render(a["tokens"], a["spans"]),
                        "llm": render(a["tokens"], m) if m else "(no majority)", "runs_agreeing": share,
                        "recordings": nrec.get(p, 0)})
        for d in sorted(dis, key=lambda d: -d["recordings"]):
            L.append(f"| {d['phrase']} | {d['labels']} | {d['confidence']} | {d['rules']} | {d['llm']} | "
                     f"{d['runs_agreeing']:.0%} |")
        L.append("")
        pd.DataFrame(dis).to_csv(run_dir / "disagreements.csv", index=False)
        out = {p: {**{k: v for k, v in a.items() if k in ("raw", "tokens", "labels")},
                   "spans": maj[p] or {s: [] for s in SLOTS}, "majority_found": maj[p] is not None}
               for p, a in rules.items()}
        (run_dir / "llm_phrase_spans.json").write_text(json.dumps(out, indent=1), encoding="utf-8")

    if len(majorities) > 1:
        names = list(majorities)
        majorities_all = {**majorities, "rules": {p: a["spans"] for p, a in rules.items()}}
        L += ["## Between models (majority answers, labeled slots)", "",
              "| A | B | exact match (phrase, slot) | phrases fully identical | token κ |", "|---|---|---:|---:|---:|"]
        keys = names + ["rules"]
        for i in range(len(keys)):
            for j in range(i + 1, len(keys)):
                A, B = majorities_all[keys[i]], majorities_all[keys[j]]
                pairs = [(A[p], B[p], s) for p, a in rules.items() for s in SLOTS if a["labels"][s] != "none"]
                ok = sum(x is not None and y is not None and x[s] == y[s] for x, y, s in pairs)
                full = sum(A[p] is not None and B[p] is not None and
                           all(A[p][s] == B[p][s] for s in SLOTS if a["labels"][s] != "none") for p, a in rules.items())
                k = cohen_kappa(*token_vectors(rules, A, B))
                L.append(f"| {keys[i]} | {keys[j]} | {ok / len(pairs):.1%} | {full}/{len(rules)} | {k:.3f} |")
        agree_all = sum(all(majorities[n][p] is not None for n in names) and
                        all(majorities[n][p] == majorities[names[0]][p] for n in names) for p in rules)
        L += ["", f"All {len(names)} models give the identical majority answer for **{agree_all}/{len(rules)}** phrases."]
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "summary.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"-> {args.out / 'summary.md'}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--prompt", type=Path, default=ROOT / "annotations/prompts/slot_matching_v1.yaml")
    ap.add_argument("--phrase-spans", type=Path, default=ROOT / "annotations/phrase_spans.json",
                    help="phrases + gold labels (spans are used only by `compare`, never sent to the model)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--provider", choices=PROVIDERS, required=True)
    r.add_argument("--model", required=True, help="exact model ID; prefer a dated snapshot if the provider has one")
    r.add_argument("--runs", type=int, default=5)
    r.add_argument("--temperature", type=float, default=0.0, help="use --temperature -1 to omit the parameter")
    r.add_argument("--seed", type=int, default=533, help="sent as `seed` (best-effort); -1 to omit")
    r.add_argument("--no-json-mode", dest="json_mode", action="store_false")
    r.add_argument("--reasoning-effort", default=None, help="only for reasoning models that accept it")
    r.add_argument("--max-tokens", type=int, default=300)
    r.add_argument("--workers", type=int, default=8)
    r.add_argument("--limit", type=int, default=0, help="only the first N phrases (smoke test)")
    r.add_argument("--out", type=Path, default=None)
    r.add_argument("--dry-run", action="store_true")
    c = sub.add_parser("compare")
    c.add_argument("run_dirs", type=Path, nargs="+")
    c.add_argument("--metadata", type=Path, default=ROOT / "data/interim/full/metadata.csv")
    c.add_argument("--out", type=Path, default=ROOT / "reports/llm_slot_matching")
    args = ap.parse_args()
    if args.cmd == "run":
        args.temperature = None if args.temperature is not None and args.temperature < 0 else args.temperature
        args.seed = None if args.seed is not None and args.seed < 0 else args.seed
        cmd_run(args)
    else:
        cmd_compare(args)


if __name__ == "__main__":
    main()
