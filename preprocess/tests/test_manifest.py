import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from aaft_prep.manifest import silence_intervals, word_alignments  # noqa: E402

WORDS = [{"label": "switch", "start": 0.40, "end": 0.75}, {"label": "the", "start": 0.75, "end": 0.90},
         {"label": "lights", "start": 1.10, "end": 1.50}, {"label": "on", "start": 1.50, "end": 1.80}]


def test_silence_is_complement_of_words():
    assert silence_intervals(WORDS, 2.30) == [[0.0, 0.4], [0.9, 1.1], [1.8, 2.3]]
    assert silence_intervals([{"label": "x", "start": 0.0, "end": 1.0}], 1.005) == []  # < 10 ms dropped


def test_word_alignments_carry_slots():
    wa = word_alignments(WORDS, {"action": [0, 3], "object": [2], "location": []})
    assert wa[0] == {"index": 0, "word": "switch", "start": 0.4, "end": 0.75, "slots": ["action"]}
    assert [w["slots"] for w in wa] == [["action"], [], ["object"], ["action"]]
    assert all(w["slots"] == [] for w in word_alignments(WORDS, None))
