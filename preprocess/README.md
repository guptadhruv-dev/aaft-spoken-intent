# AAFT preprocessing — Fluent Speech Commands

Turns FSC into a JSONL manifest with word-level attention targets for Attention-Augmented Fine-Tuning.
Full write-up: `reports/preprocessing_report.md`.

```json
{"audio_path": "wavs/speakers/<spk>/<utt>.wav", "utt_id": "...", "speaker_id": "...",
 "transcription": "switch the lights on", "transcription_raw": "Switch the lights on",
 "labels": {"action": "activate", "object": "lights", "location": "none"},
 "attention_targets": {"action": [[0.0, 0.35], [0.92, 1.25]], "object": [[0.54, 0.92]], "location": []},
 "word_alignments": [{"index": 0, "word": "switch", "start": 0.0, "end": 0.35, "slots": ["action"]}, ...],
 "silence": [[1.25, 2.1]], "duration": 2.1,
 "splits": {"original": "train", "mase_unseen": "train", "mase_challenge": "valid"},
 "annotation_confidence": "explicit", "qc": {"flags": [], "targets_reliable": true, ...}}
```

- Released manifests: `data/processed/fsc_aaft_full.jsonl` (30,043 recordings) and `fsc_aaft_pilot.jsonl` (100).
- `audio_path` is relative to `data/raw/fluent_speech_commands_dataset/`; all times are in seconds.
- `attention_targets`: adjacent target words (gap ≤ 0.1 s) are merged. Empty list = no target
  (slot is `none`, or no word expresses it) — skip the attention loss for that slot.
- `word_alignments[i].slots`: slots word *i* is a target for (empty = function word).
- `silence`: everything not covered by a word (leading, between-word, trailing).
- `qc.targets_reliable == false`: skip the attention loss for the whole recording.
- `splits.mase_*` ∈ {train, valid, speaker_test, utterance_test, excluded}.

## Setup

```bash
conda env create -f environment.yml          # env "aaft-prep" (MFA 3.x, CPU)
conda run -n aaft-prep mfa model download dictionary english_us_arpa
conda run -n aaft-prep mfa model download acoustic english_us_arpa
# data: fluent.tar.gz -> data/raw/fluent_speech_commands_dataset/
# optional MASE splits -> data/raw/mase_splits/{unseen,challenge}_splits/*.csv
#   (github.com/maseEval/mase, slu_splits/fluent_speech_commands)
```

`cross_align_mms.py` and `human_agreement.py` need a separate env with PyTorch and torchaudio ≥ 2.1
(plus pandas, soundfile, pyyaml).

## Pipeline

| step | command | output |
|---|---|---|
| phrase → slot words (rules) | `python -I scripts/build_phrase_annotations.py ...` | `annotations/phrase_spans.json`, `reports/phrase_matching_table.*` |
| corpus, dict, MFA align, manifest, QC | `python -I scripts/run_pipeline.py --subset pilot\|full --stages all` | `data/processed/fsc_aaft_<subset>.jsonl`, `reports/qc/<subset>/` |
| rebuild manifest only (rules changed) | `python -I scripts/run_pipeline.py --subset full --stages build qc` | same |
| MFA vs. MMS_FA | `python -I scripts/cross_align_mms.py <manifest> <fsc_root> reports/qc/full --n 300` | `reports/qc/full/cross_align_*` |
| human labels vs. aligners | `python -I scripts/make_human_label_pack.py ...`, then `scripts/human_agreement.py` | `annotations/human_alignment/`, `reports/human_agreement/` |
| LLM validation of slot words | `python -I scripts/llm_slot_matching.py run\|compare ...`, `scripts/llm_probe_models.py` | `reports/llm_slot_matching/` |
| inspection helpers | `scripts/count_oov.py`, `scripts/inspect_mase_splits.py` | `reports/` |

Each script's docstring has its full command. Config: `configs/preprocess.yaml`. Slot rules:
`annotations/slot_lexicon.yaml`, `annotations/overrides.yaml`; LLM prompt: `annotations/prompts/`;
extra pronunciations: `annotations/custom_dict.txt`. Tests: `python -m pytest tests`.

## Layout

```
annotations/   slot rules, generated phrase spans, LLM prompt, human Praat labels
configs/       pipeline config
scripts/       entry points
src/aaft_prep/ library (text normalization, slot annotation, MFA I/O, manifest, QC, LLM matching)
tests/         pytest
reports/       generated summaries
data/          raw / interim / processed (not versioned)
```

## Known MFA quirks (Windows, MFA 3.4.5)

- `mfa validate` prints `ERROR There was an error in the run` at the end even on success (exit code 0).
- `WinError 1314` (symlink privilege) lines in the MFA log are harmless; MFA falls back to copying.
- Calling the env's `python.exe` directly works: `aaft_prep` puts the env's DLL dirs on PATH.
