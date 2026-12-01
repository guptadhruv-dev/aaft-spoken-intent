import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from aaft_prep.annotate import render  # noqa: E402
from aaft_prep.llm_match import (build_messages, cohen_kappa, examples, load_prompt,  # noqa: E402
                                 majority, parse_answer)

PROMPTS = {v: load_prompt(ROOT / f"annotations/prompts/slot_matching_v{v}.yaml") for v in (1, 2)}
PROMPT = PROMPTS[2]


def test_examples_not_in_dataset_and_valid():
    spans = json.loads((ROOT / "annotations/phrase_spans.json").read_text(encoding="utf-8"))
    for p in PROMPTS.values():
        for ex in examples(p):
            assert " ".join(map(str, ex["tokens"])) not in spans
            assert all(isinstance(t, str) for t in ex["tokens"])  # "off"/"on" not parsed as YAML booleans
            assert parse_answer(json.dumps(ex["answer"]), len(ex["tokens"]))[1] is None
    assert examples(PROMPTS[1])[0]["answer"] == {"action": [0, 4], "object": [3], "location": [2]}
    assert examples(PROMPTS[2])[0]["answer"] == {"action": [4], "object": [3], "location": [2]}


def test_messages_are_deterministic_and_never_contain_rule_spans():
    labels = {"action": "activate", "object": "lights", "location": "none"}
    m1 = build_messages(PROMPT, ["turn", "the", "lights", "on"], labels)
    m2 = build_messages(PROMPT, ["turn", "the", "lights", "on"], labels)
    n_ex = len(examples(PROMPT))
    assert m1 == m2 and [m["role"] for m in m1] == ["system"] + ["user", "assistant"] * n_ex + ["user"]
    assert len(build_messages(PROMPTS[1], ["turn"], labels)) == 4
    assert m1[-1]["content"] == "Tokens: 0:turn 1:the 2:lights 3:on\n" \
                                "Labels: action=activate; object=lights; location=none"


def test_parse_answer_validation():
    assert parse_answer('{"action":[3,0,0],"object":[2],"location":[]}', 4)[0] == \
        {"action": [0, 3], "object": [2], "location": []}
    assert parse_answer('```json\n{"action":[0],"object":[],"location":[]}\n```', 2)[1] is None
    assert parse_answer('{"action":[5],"object":[],"location":[]}', 4)[1] == "action: index out of range"
    assert parse_answer('{"action":[0]}', 4)[1] == "missing slot keys"
    assert parse_answer('{"action":[true],"object":[],"location":[]}', 4)[1] is not None
    assert parse_answer("not json", 4)[0] is None


def test_majority_and_ties():
    a = {"action": [0], "object": [], "location": []}
    b = {"action": [0, 1], "object": [], "location": []}
    assert majority([a, a, b]) == (a, 2 / 3)
    assert majority([a, b, None])[0] is None      # tie -> no majority
    assert majority([None, None]) == (None, 0.0)


def test_kappa_and_render():
    assert cohen_kappa([1, 0, 1, 0], [1, 0, 1, 0]) == 1.0
    assert abs(cohen_kappa([1, 1, 0, 0], [1, 0, 1, 0])) < 1e-9
    assert render(["switch", "the", "lights", "on"], {"action": [0, 3], "object": [2]}) == \
        "[switch]A the [lights]O [on]A"
