import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from aaft_prep.annotate import annotate_phrase  # noqa: E402
from aaft_prep.text import tokenize  # noqa: E402

LEX = yaml.safe_load((ROOT / "annotations/slot_lexicon.yaml").read_text(encoding="utf-8"))
OVR = yaml.safe_load((ROOT / "annotations/overrides.yaml").read_text(encoding="utf-8"))


def ann(raw, a, o="none", l="none"):
    return annotate_phrase(raw, {"action": a, "object": o, "location": l}, LEX, OVR)


def test_tokenize_curly_apostrophe_and_punctuation():
    assert tokenize("It’s too loud, turn it down") == ["it's", "too", "loud", "turn", "it", "down"]
    assert tokenize("I need to practice my Chinese. Switch the language")[5] == "chinese"


def test_on_off_not_parsed_as_yaml_booleans():
    assert "on" in LEX["action"]["activate"] and "off" in LEX["action"]["deactivate"]


def test_general_verb_not_marked_particle_is():
    a = ann("Switch the lights on", "activate", "lights")
    assert a.spans == {"action": [3], "object": [2], "location": []}
    assert a.confidence == "explicit"
    assert ann("Turn up the heat", "increase", "heat").spans["action"] == [1]


def test_verb_with_own_meaning_marked():
    assert ann("Switch the language", "change language").spans["action"] == [0, 2]
    assert ann("Go get me some juice", "bring", "juice").spans["action"] == [1]


def test_object_modifier_not_marked():
    assert ann("Decrease audio volume", "decrease", "volume").spans["object"] == [2]


def test_single_word_expresses_two_slots():
    a = ann("Resume", "activate", "music")
    assert a.spans["action"] == a.spans["object"] == [0] and a.confidence == "shared"


def test_explicit_object_beats_implicit_cue():
    assert ann("Play music", "activate", "music").spans["object"] == [1]


def test_pronoun_object_is_missing():
    a = ann("Turn it down", "decrease", "volume")
    assert a.spans["object"] == [] and a.confidence == "missing"


def test_pragmatic_override():
    a = ann("Too loud", "decrease", "volume")
    assert a.spans["action"] == [0, 1] and a.confidence == "pragmatic"


def test_slot_intervals_merge_adjacent_and_keep_disjoint():
    from aaft_prep.manifest import slot_intervals
    words = [{"start": 0.0, "end": 0.35}, {"start": 0.35, "end": 0.54},
             {"start": 0.54, "end": 0.92}, {"start": 0.92, "end": 1.25}]
    assert slot_intervals([0, 3], words) == [[0.0, 0.35], [0.92, 1.25]]   # "switch ... on"
    assert slot_intervals([1, 2], words) == [[0.35, 0.92]]                # adjacent -> merged
    far = [{"start": 0.0, "end": 0.2}, {"start": 0.5, "end": 0.7}]
    assert slot_intervals([0, 1], far) == [[0.0, 0.2], [0.5, 0.7]]        # gap > 0.1 s -> kept apart
