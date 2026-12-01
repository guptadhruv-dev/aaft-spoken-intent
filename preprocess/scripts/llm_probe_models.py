"""Probe which request parameters each chat model accepts (one tiny call per setting).

  python -I scripts/llm_probe_models.py --out reports/llm_slot_matching/model_capabilities.md
"""
import argparse
import json
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from openai import OpenAI

PROVIDERS = {"openai": (None, "OPENAI_API_KEY"), "deepseek": ("https://api.deepseek.com", "DEEPSEEK_API_KEY")}
MSG = [{"role": "user", "content": 'Reply with the JSON object {"ok": true} and nothing else.'}]
TESTS = {
    "plain": {},
    "temperature=0": {"temperature": 0},
    "seed": {"seed": 533},
    "json_mode": {"response_format": {"type": "json_object"}},
    "logprobs": {"logprobs": True, "top_logprobs": 3},
    "effort=none": {"reasoning_effort": "none"},
    "effort=minimal": {"reasoning_effort": "minimal"},
    "effort=low": {"reasoning_effort": "low"},
}
SKIP = ("pro", "codex", "healthcare", "audio", "image", "realtime", "transcribe", "tts", "whisper", "embedding",
        "moderation", "search", "live", "chat-latest")


def reasoning_tokens(usage) -> int | None:
    d = getattr(usage, "completion_tokens_details", None)
    return getattr(d, "reasoning_tokens", None) if d else None


def probe(client: OpenAI, provider: str, model: str) -> dict:
    row = {"provider": provider, "model": model}
    for name, extra in TESTS.items():
        tok = {"max_completion_tokens" if provider == "openai" else "max_tokens": 2000}
        try:
            r = client.chat.completions.create(model=model, messages=MSG, **tok, **extra)
            msg = r.choices[0].message
            rt = reasoning_tokens(r.usage)
            if rt is None and getattr(msg, "reasoning_content", None):  # DeepSeek-style thinking output
                rt = "yes (reasoning_content)"
            row[name] = "ok"
            if name == "plain":
                row["served_model"] = r.model
                row["reasoning_tokens_default"] = rt
                row["system_fingerprint"] = bool(getattr(r, "system_fingerprint", None))
            if name.startswith("effort="):
                row[name] = f"ok (reasoning tokens {rt})"
            if name == "logprobs":
                row[name] = "ok" if r.choices[0].logprobs else "accepted, none returned"
        except Exception as e:
            msg = getattr(e, "message", str(e))
            row[name] = "rejected: " + msg.replace("\n", " ")[:90]
    return row


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--models", nargs="*", default=None, help="provider:model, default = all chat models listed")
    args = ap.parse_args()
    clients = {p: OpenAI(api_key=os.environ[k], base_url=b, max_retries=3, timeout=120)
               for p, (b, k) in PROVIDERS.items() if os.environ.get(k)}
    if args.models:
        jobs = [tuple(m.split(":", 1)) for m in args.models]
    else:
        jobs = [(p, m.id) for p, c in clients.items() for m in c.models.list()
                if p == "deepseek" or (m.id.startswith(("gpt-", "o")) and not any(s in m.id for s in SKIP))]
    print(f"probing {len(jobs)} models x {len(TESTS)} settings", file=sys.stderr)
    with ThreadPoolExecutor(8) as ex:
        rows = list(ex.map(lambda j: probe(clients[j[0]], *j), sorted(jobs)))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.with_suffix(".json").write_text(json.dumps(rows, indent=1), encoding="utf-8")
    cols = ["plain", "reasoning_tokens_default"] + [t for t in TESTS if t != "plain"]
    L = [f"# Chat model capabilities (probed {time.strftime('%Y-%m-%d')})", "",
         "| provider | model | " + " | ".join(cols) + " |", "|---|---|" + "---|" * len(cols)]
    for r in rows:
        L.append(f"| {r['provider']} | {r['model']} | " + " | ".join(str(r.get(c, "")) for c in cols) + " |")
    args.out.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"-> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
