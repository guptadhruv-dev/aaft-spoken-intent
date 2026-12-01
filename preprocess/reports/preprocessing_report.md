# FSC preprocessing for AAFT — report

*2026-11-27. Repo: this standalone preprocessing repo (to be merged into the team repo).*

**Summary.** All 30,043 Fluent Speech Commands (FSC) recordings were force-aligned with the
Montreal Forced Aligner (MFA) and turned into a JSONL manifest with per-slot word-level
attention targets. 29,962 recordings (99.7%) have reliable targets. Two other sources agree
with MFA's word boundaries to about 30 ms (median): an independent CTC aligner (MMS_FA), and
a hand-labeled sample (Praat). Spans are good enough for **soft (Gaussian-edged)** attention
targets with σ ≈ 40 ms. They are not exact frame-level ground truth.

Output: `data/processed/fsc_aaft_full.jsonl` (one JSON record per line; git-ignored, rebuild with
`scripts/run_pipeline.py --subset full`).

---

## 1. Method and hyperparameters

### 1.1 Data

| | |
|---|---|
| Recordings | 30,043 WAV, 16 kHz mono, 97 speakers |
| Phrases / intents | 248 distinct phrasings, 31 (action, object, location) intents |
| Transcripts | Provided by FSC (`transcription` column), so **no ASR was needed** |
| Splits carried | original FSC train/valid/test + MASE *Unseen* and *Challenge* splits (Arora et al. 2021) |

MASE splits hold out phrasings (`utterance_test`) or speakers (`speaker_test`) to test generalization.
About 620 recordings per MASE family are not in any MASE split (`excluded`).

### 1.2 Pipeline

```
FSC csv + wav ─► text normalization ─► phrase → slot-word rules ─► MFA align (words + phones)
             ─► attention targets (word spans per slot) ─► automatic QC flags ─► JSONL manifest
                                                   └─► MMS_FA cross-check (sample) + human labels (sample)
```

**Step 1. Text normalization** (`src/aaft_prep/text.py`). Lowercase, curly → straight apostrophes,
other punctuation removed, whitespace collapsed. MFA aligns these same tokens, and the
manifest's `transcription` uses them too.

**Step 2. Phrase → slot words** (`annotations/slot_lexicon.yaml`, `annotations/overrides.yaml`,
generated output `annotations/phrase_spans.json`, review table `reports/phrase_matching_table.md`).
FSC gives intent labels but not *which words* express them. We matched words to slots once per
phrase (248 phrases) with lexicon rules conditioned on the gold label, then validated the result with
four LLM annotators and two rounds of manual review (`reports/llm_slot_matching/validation_report.md`):

- the criteria: minimum set of words, substitution and deletion tests; general verbs (turn, make,
  put, go) are not marked, the particle or adjective is ("turn the lights **on**"); modifiers and
  generic words are not marked ("audio **volume**", "language settings").
- action words, e.g. `activate`: on / play / resume / start.
- object words, explicit (lights, lamp, temperature/heating, volume/sound, …) or implicit when
  no explicit word exists (hotter → heat, louder → volume, play/pause → music).
- location words: bedroom, kitchen, washroom/bathroom.
- hand overrides for pragmatic phrases ("too loud" → action = *too loud*; "I can't hear that") and
  103 phrases decided in the manual review (`annotations/manual_slot_review/`).

Each phrase gets a confidence class:

| confidence | meaning | phrases | recordings |
|---|---|---:|---:|
| explicit | every labeled slot has its own word(s) | 222 | 26,878 |
| shared | one word expresses two slots ("resume" = activate + music) or the object is implied | 18 | 2,192 |
| pragmatic | hand-annotated, no lexical cue ("too loud") | 8 | 973 |

**Step 3. Forced alignment (MFA).**

| setting | value |
|---|---|
| Tool | Montreal Forced Aligner 3.4.5 (conda-forge, env `aaft-prep`) |
| Acoustic model / dictionary | pretrained `english_us_arpa` (HMM-GMM, ARPAbet) |
| Out-of-vocabulary words (OOV) | 1 word: `phone's` (447 recordings) → added `F OW1 N Z` in `annotations/custom_dict.txt` |
| Beam / retry beam | 10 / 40 |
| Frame shift / min phone duration | 10 ms / 30 ms (MFA defaults) |
| Parallel jobs | 12 (CPU) |
| Validation | `mfa validate --ignore_acoustics` before `mfa align` |
| Output | JSON word + phone intervals |
| Runtime, full set | ≈ 10.5 min |

**Hardware.** MFA is CPU-only, so it doesn't use a GPU. The local RTX 5070 (torch 2.11 + CUDA 12.8)
works and was used for the MMS_FA cross-check.

**Step 4. Attention targets** (`src/aaft_prep/manifest.py`). For each slot, the MFA intervals of its
words are taken. Consecutive target words with a gap ≤ **0.10 s** are merged into one interval.
Non-adjacent words stay separate intervals ("switch … on"). Spans are **not trimmed or padded**;
softening is left to the training side (section 3).

**Step 5. Automatic QC** (`configs/preprocess.yaml → qc`), stored per record in `qc.flags`:

| flag | rule | threshold |
|---|---|---|
| `align_failed` | MFA produced no alignment | – |
| `word_mismatch` | aligned words ≠ transcript tokens | – |
| `audio_dropout` | one internal run of exact digital zeros | ≥ 0.9 s |
| `no_target_<slot>` | slot labeled but no word expresses it | – |
| `short_target_word` | target word duration | < 50 ms |
| `target_phones_at_floor` | mean phone duration of a target word at MFA's 30 ms floor | ≤ 31 ms |
| `word_dur_outlier` | word duration vs. the same word elsewhere (robust z, MAD; words with ≥ 10 occurrences) | \|z\| > 4 |
| `long_lead_sil` / `long_trail_sil` | silence before first / after last word | > 3 s |
| `low_speech_ratio` | aligned speech / clip duration | < 0.15 |
| `digital_zero_in_target` | digital-zero run overlapping a target span | ≥ 50 ms |

The first three flags make `qc.targets_reliable = false`. The rest are informational.
MFA's per-utterance speech log-likelihood, phone-duration deviation and SNR are also stored.

**Step 6. Independent checks.**
- *Cross-aligner:* torchaudio `MMS_FA` (wav2vec2-style CTC, character-level, 20 ms frames), run on
  300 recordings stratified round-robin over phrases (seed 533).
- *Human:* one annotator hand-labeled word boundaries in Praat on 10 recordings (one per intent and
  per speaker), blind to MFA timings. Non-word sounds were marked `<x>`. 8 of 10 files are labeled so far.
- *Manual inspection pack:* `data/interim/full/manual_pack/index.html` shows spectrograms with
  boundaries and target spans plus audio, for random and most-suspicious recordings.

---

## 2. Alignment quality

### 2.1 Coverage (full set)

| | |
|---|---|
| Reliable targets (`targets_reliable`) | **29,962 / 30,043 (99.7%)** |
| No QC flag at all | 28,160 (93.7%) |
| Reliable coverage per split | ≥ 99.5% in every original and MASE split |
| Slots with a target | action 29,962/29,962 · object 28,692/28,692 · location 11,618/11,618 |
| Mean target span | action 0.39 s · object 0.46 s · location 0.50 s (≈ 18–21% of the clip) |

Every labeled slot has a target. In "turn it up/down" the object is carried by the particle
(`[up]` = increase + volume), since "it" is never marked.

**Excluded recordings are audio problems, not aligner errors:**
- 65 `align_failed`. 39 are from one speaker (`d2waAp3pEjiWgrDEY`) whose files cut to digital
  silence after ≈ 0.25 s; most of the rest are near-silent.
- 55 `audio_dropout`, a distinct cluster of ≈ 1 s digital-zero gaps in the middle of speech. MFA
  still aligns these but squeezes the words around the gap (e.g. `lights` = 80 ms). 39 of the 55
  overlap with the failures above.

Informational flags: `word_dur_outlier` 5.4% (mostly function words "the", "in"),
`target_phones_at_floor` 1.1%, `short_target_word` 0.2%, everything else < 0.1%.
Details are in `reports/qc/full/summary.md`.

FSC audio quirk: ≈ 10% of files have zero-padded edges and ≈ 6% have short internal zero runs (a
noise gate). These are harmless unless they reach the ≈ 1 s dropout length.

### 2.2 MFA vs. MMS_FA (300 recordings, 1,314 words)

Δ = MMS − MFA boundary time; start and end boundaries pooled.

| group | words | median \|Δ\| | ≤ 20 ms | ≤ 50 ms | > 100 ms |
|---|---:|---:|---:|---:|---:|
| all words | 1,314 | 27 ms | 39% | 72% | 7% |
| target words | 845 | 38 ms | 29% | 63% | 9% |
| non-target words | 469 | 16 ms | 58% | 88% | 3% |
| action | 464 | 32 ms | 35% | 67% | 8% |
| object | 293 | 44 ms | 23% | 59% | 12% |
| location | 115 | 46 ms | 17% | 55% | 9% |

There is a systematic offset: MMS starts words **33 ms later** and ends them **17 ms earlier** (median).
**MFA spans are slightly wider than MMS spans.** Target words disagree more than function words
because they are longer, often utterance-final, and border silence, where "end of word" is fuzzy.
Source: `reports/qc/full/cross_align_summary.md`.

### 2.3 Human vs. MFA vs. MMS (8 recordings, 33 words, 1 annotator)

| pair | median \|Δ\| | ≤ 20 ms | ≤ 50 ms | > 100 ms |
|---|---:|---:|---:|---:|
| MFA vs. human | 31 ms | 27% | 74% | 15% |
| MMS vs. human | 40 ms | 30% | 56% | 11% |
| MFA vs. MMS (same words) | 28 ms | 42% | 68% | 12% |

Target words only: MFA vs. human is 79% within 50 ms; MMS vs. human 60%.

Overlap of each slot's target span with the human span (19 slot spans):

| aligner | mean IoU | min IoU | human span covered | extra time outside human span | human time missed |
|---|---:|---:|---:|---:|---:|
| MFA | 0.78 | 0.33 | 92% | 71 ms | 55 ms |
| MMS | 0.77 | 0.37 | 83% | 26 ms | 77 ms |

**Takeaways**
- MFA is about as close to the human as the two aligners are to each other: ≈ 30 ms median
  error, roughly 3 MFA frames or 1.5 frames of a 20 ms SSL encoder.
- MFA spans tend to be **too wide rather than too narrow**. They cover 92% of the human span, so
  target words are rarely cut off, but they spill ≈ 70 ms into neighbors or silence.
- MFA's two large errors were both on target words:
  - It absorbs unscripted sounds (a filler marked `<x>`) into the next word: "temperature" started
    321 ms early.
  - It misplaced a boundary after a mid-utterance pause ("increase … the heating"), which was caught
    by `word_dur_outlier` but is not excluded.
- Caveat: this is a small sample with a single annotator. It measures human vs. aligner, **not**
  agreement between human annotators.

Source: `reports/human_agreement/summary.md` (per-word table), `words.csv`, `target_spans.csv`.

---

## 3. Using the preprocessed data

### 3.1 Record format

```json
{"audio_path": "wavs/speakers/<spk>/<utt>.wav",          // relative to data/raw/fluent_speech_commands_dataset/
 "utt_id": "...", "speaker_id": "...",
 "transcription": "switch the lights on", "transcription_raw": "Switch the lights on",
 "labels": {"action": "activate", "object": "lights", "location": "none"},
 "attention_targets": {"action": [[0.0, 0.35], [0.92, 1.25]], "object": [[0.54, 0.92]], "location": []},
 "word_alignments": [{"index": 0, "word": "switch", "start": 0.0, "end": 0.35, "slots": ["action"]},
                     {"index": 1, "word": "the", "start": 0.35, "end": 0.54, "slots": []}, ...],
 "silence": [[1.25, 2.1]],                                   // non-speech (complement of the words, s)
 "duration": 2.1,
 "splits": {"original": "train", "mase_unseen": "train", "mase_challenge": "valid"},
 "annotation_confidence": "explicit",                          // explicit | shared | pragmatic | missing
 "qc": {"flags": [], "targets_reliable": true, "lead_sil": 0.3, "speech_log_likelihood": -51.3, ...}}
```

```python
import json
recs = [json.loads(l) for l in open("data/processed/fsc_aaft_full.jsonl", encoding="utf-8")]
train = [r for r in recs if r["splits"]["original"] == "train"]     # or splits["mase_unseen"], ...
```

### 3.2 When to apply the attention loss

| case | classification loss | attention loss |
|---|---|---|
| `qc.targets_reliable == false` (81 recordings) | yes | **skip the whole recording** |
| `attention_targets[slot] == []` (slot is `none`, or the alignment failed) | yes | **skip that slot** |
| `annotation_confidence` in shared / pragmatic | yes | use; optionally down-weight or ablate |
| everything else | yes | use |

Don't drop recordings from the classification data because of QC flags. Only the attention
supervision depends on alignment.

### 3.3 Gaussian (soft-boundary) attention maps

The spans are precise to about ±30–40 ms and lean slightly wide. A hard 0/1 mask would therefore
penalize the model for attending to frames right at a boundary that may well belong to the word.
Recommended target: **the box [start, end] convolved with a Gaussian** of width σ. Its value is ≈ 1
inside the word, exactly 0.5 at the labeled boundary, and decays smoothly outside. It has a closed form:

```python
import numpy as np
from scipy.special import ndtr  # standard normal CDF

def soft_target(intervals, n_frames, hop=0.02, sigma=0.04):
    """intervals: [[s, e], ...] in seconds -> attention target over encoder frames (sums to 1).

    hop: encoder frame shift (wav2vec2 / HuBERT / WavLM at 16 kHz: 320 samples = 20 ms).
    sigma: boundary softness in seconds (≈ the measured median boundary error, 30–40 ms).
    """
    if not intervals:
        return None                                  # no target -> skip attention loss for this slot
    t = (np.arange(n_frames) + 0.5) * hop            # frame centers
    m = np.zeros(n_frames)
    for s, e in intervals:                           # several intervals ("switch ... on") -> union
        m = np.maximum(m, ndtr((t - s) / sigma) - ndtr((t - e) / sigma))
    return m / m.sum()                               # distribution for KL / cross-entropy vs. attention
```

Notes for choosing parameters:
- **σ ≈ 40 ms** matches the measured disagreement: median 31 ms MFA vs. human and 27–38 ms MFA vs. MMS.
  Try σ ∈ {20, 40, 80} ms as an ablation. Larger σ gives a weaker but safer signal.
- **Use the encoder's real frame count and hop.** Compute `n_frames` from the model output, not from
  `duration / hop`, because convolutional front-ends drop a frame or two at the end.
- **Optional bias correction.** MFA spans spill ≈ 70 ms beyond human spans in total. Shrinking each
  interval by ~15–20 ms per side before softening moves it toward the human / MMS boundaries. This is
  optional, since the Gaussian already absorbs most of it.
- **Normalize per slot**, so each slot's target is a distribution over frames. Shared words (e.g.
  "resume" → action and object) produce identical targets for both slots, which is intended.
- With multi-head or multi-layer attention, decide which heads or layers get supervised. The targets
  don't depend on that choice.

### 3.4 Reproducing / extending

| step | command (env) |
|---|---|
| phrase rules → spans | `python -I scripts/build_phrase_annotations.py ...` (`aaft-prep`) |
| align + manifest + QC | `python -I scripts/run_pipeline.py --subset full --stages all` (`aaft-prep`) |
| MFA vs. MMS check | `python -I scripts/cross_align_mms.py <manifest> <fsc_root> <out> --n 300` (PyTorch env) |
| human vs. aligners | `python -I scripts/human_agreement.py annotations/human_alignment <manifest> <fsc_root> reports/human_agreement` (PyTorch env) |

Setup is in `README.md`, and all thresholds are in `configs/preprocess.yaml`.

## 4. Limitations and open items

- Human agreement is based on 8 recordings and one annotator. Labeling the remaining 2 files, plus a
  second annotator on the same files, would provide an actual inter-annotator baseline.
- MFA cannot model unscripted sounds (fillers, false starts); they are absorbed into adjacent words.
  This is rare in FSC's short read commands, but it does occur.
- `word_dur_outlier` (5.4%) catches some real misalignments but is dominated by function words.
  A stricter rule using only target words could replace `targets_reliable` if needed.
- Phrase → slot matching is rule-based, checked against four LLMs and reviewed by one human. The
  `shared` and `pragmatic` phrases (26 of 248) and the 52 phrases where the LLMs disagree with the
  final labels are interpretive and worth an ablation. A second human annotator would give an
  inter-annotator baseline.





{"audio_path": "wavs/speakers/2BqVo8kVB2Skwgyb/0a3129c0-4474-11e9-a9a5-5dbec3b8816a.wav", "utt_id": "0a3129c0-4474-11e9-a9a5-5dbec3b8816a", 

"speaker_id": "2BqVo8kVB2Skwgyb", 

"transcription": "change language", 

"transcription_raw": "Change language", 

"labels": {"action": "change language", "object": "none", "location": "none"}, "attention_targets": 

{"action": [[0.34, 1.7]], "object": [], "location": []}, 

"word_alignments": [{"index": 0, "word": "change", "start": 0.34, "end": 0.8, "slots": ["action"]}, {"index": 1, "word": "language", "start": 0.8, "end": 1.7, "slots": ["action"]}], 

"silence": [[0.0, 0.34], [1.7, 1.858]], 

"duration": 1.858, 

"splits": {"original": "train", "mase_unseen": "train", "mase_challenge": "train"}, "annotation_confidence": "explicit", "qc": {"flags": [], "targets_reliable": true, "lead_sil": 0.34, "trail_sil": 0.158, "speech_ratio": 0.732, "min_target_word_dur": 0.46, "min_target_phone_dur": 0.115, "internal_zero_s": 0, "max_internal_zero_s": 0.0, "speech_log_likelihood": -55.807, "phone_duration_deviation": 2.415, "snr": 22.184}}
