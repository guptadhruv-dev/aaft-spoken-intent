# Phrase → slot-word matching: rules, LLM annotators and manual review

## Procedure

The slot words for each of the 248 FSC phrases (which words carry the action, object and location)
were set in four steps:

1. **Rules (Claude-drafted).** Lexicon + overrides (`annotations/slot_lexicon.yaml`, `overrides.yaml`).
2. **Round 1.** Four LLMs annotated every phrase with a one-shot prompt (v1). The 76 phrases where any model
   differed from the rules were reviewed by hand (`annotations/manual_slot_review/slot_review_decisions_v1.csv`).
3. **Round 2.** The review notes were turned into written criteria (below), in both the rule file and a new
   few-shot prompt (v2). The four LLMs were rerun; the 58 phrases where any model still differed were reviewed
   again (`slot_review_decisions_v2.csv`), and 4 consistency rulings were added (`slot_review_decisions_v3.csv`).
4. **Final labels** = rules + round 1 + round 2 + rulings, later decisions winning
   (`annotations/phrase_spans.json`). 103 phrases were decided by hand; the general rules alone reproduce 96 of them.

Review pages: `annotations/manual_slot_review/review.html` (round 1), `review_v2.html` (round 2),
`review_v3.html` (models vs. final labels).

## Annotation criteria

Stated in the rule file and in prompt v2 (`annotations/prompts/slot_matching_v2.yaml`), without word lists:

1. **Minimum set.** Mark only the words that distinguish the label from other values of the same slot.
2. **Substitution test.** A word belongs to a slot if replacing it would change that slot's label.
3. **Deletion test.** A word belongs to a slot if deleting it leaves the label unclear; not if another word
   already carries it.
4. **General verbs** (turn, make, put, go, switch + on/off) are not marked; the particle or adjective is.
   Verbs with their own meaning (increase, bring, get, switch/set/change the language) are marked.
5. **Modifiers and generic words** are not marked ("audio volume" → volume; "settings", "levels", "different").
6. One word may express several slots ("louder" = increase + volume).
7. Meaning is judged as an ordinary English speaker would, not by which words co-occur with which labels
   in FSC (in FSC "juice" only occurs with *bring*, but it is not an action word).

Conventions fixed by the manual review: "heat" is object only (also in "heat up"); single-word commands
(play, pause, stop, resume) and comparatives (louder, hotter) mark action + object; "too" in "too loud/quiet"
is an action word when no other word carries the action; "music" in "make the music louder/softer" is
marked as object; with a pronoun object ("turn it down") the particle marks action + object.

## Models and settings

Each phrase was sent 5 times to each model, per prompt version: 4,960 calls per round, all returned valid
JSON. The majority over the 5 runs is the model's answer.

| model | provider | temperature | reasoning | other |
|---|---|---|---|---|
| `gpt-5.4-2026-03-05` | OpenAI | 0 | off (`reasoning_effort=none`) | seed 533, JSON mode |
| `gpt-4.1-2025-04-14` | OpenAI | 0 | none (non-reasoning model) | seed 533, JSON mode |
| `deepseek-v4-pro` | DeepSeek | 0 | off (`reasoning_effort=none`) | seed 533, JSON mode |
| `deepseek-flash` | DeepSeek | 0 | off (`reasoning_effort=none`) | seed 533, JSON mode |

How the models were chosen (`model_capabilities.md`, 41 chat models probed): temperature 0 together
with reasoning off is possible only on DeepSeek, GPT‑4o/4.1 and GPT‑5.1–5.4. GPT‑5.5 and later reject
`temperature` entirely. Both DeepSeek models think by default. DeepSeek models have no dated
snapshots, so the served model name and `system_fingerprint` are logged with every response.

| prompt | file | content | tokens per call |
|---|---|---|---:|
| v1 | `slot_matching_v1.yaml` | 7 generic rules, 1 worked example | ≈ 350 |
| v2 | `slot_matching_v2.yaml` | the criteria above, 7 worked examples (none from FSC) | ≈ 880 |

Reproduce: `scripts/llm_slot_matching.py --prompt <file> run --provider … --model … --runs 5
[--reasoning-effort none]`, then `scripts/llm_slot_matching.py compare <run dirs>`.
Raw responses: `reports/llm_slot_matching/<provider>__<model>__v{1,2}/raw.jsonl`; summaries:
`summary.md` (v1), `v2/summary.md` (v2 vs. final labels).

## Results

**Run-to-run consistency** (phrases identical across the 5 runs, temperature 0):

| model | v1 | v2 |
|---|---:|---:|
| gpt‑5.4 | 236/248 | 245/248 |
| gpt‑4.1 | 223/248 | 242/248 |
| deepseek‑v4‑pro | 235/248 | 231/248 |
| deepseek‑flash | 235/248 | 244/248 |

Temperature 0 is not deterministic (gpt‑4.1 was served by 16 backend versions in v1, 26 in v2), so repeated
runs and a majority vote are needed.

**Agreement with the labels** (majority answer; labeled slots only; κ = Cohen's kappa over tokens;
"phrases" = all labeled slots identical):

| model | v1 vs. original rules: phrases | κ | v1 vs. final labels: phrases | v2 vs. final labels: phrases | κ |
|---|---:|---:|---:|---:|---:|
| gpt‑5.4 | 225 | 0.975 | 129 | 222 | 0.967 |
| gpt‑4.1 | 195 | 0.939 | 114 | 233 | 0.983 |
| deepseek‑v4‑pro | 204 | 0.949 | 101 | 215 | 0.964 |
| deepseek‑flash | 215 | 0.951 | 112 | 227 | 0.973 |

v2 vs. final labels per slot (exact match): action 89.5–97.6%, object 96.2–97.0%, location 100%.

**Agreement between models:** κ 0.937–0.953 (v1) → 0.952–0.981 (v2). All 4 models give the identical
answer for 177/248 phrases with v1 and 203/248 with v2.

**Reading the numbers.**
- The v1 answers fit the final labels poorly (101–129 phrases), the v2 answers well (215–233). The gain
  comes from the prompt: the models apply the written criteria much as the human reviewer did (general
  verbs unmarked, modifiers and generic words unmarked).
- The v2 prompt was written *after* round 1, from the reviewer's notes. v2 agreement therefore shows that
  the criteria are stated clearly enough for other annotators to apply; it is not an independent check of the
  final labels.
- All 52 phrases where a model still differs were decided by hand (rounds 2–3); none of the phrases the
  reviewer did not see is disputed. The remaining differences are the conventions listed above, where the
  reviewer deliberately chose against the models.
- Agreement among LLMs and one human reviewer measures consistency, not correctness. A second human
  annotator on the same 248 phrases would give a human inter-annotator baseline.

## Phrases where models differ from the final labels

52 of 248 phrases (6,154 of 30,043 recordings). Notation: `[word]A` action, `O` object, `L` location, `A+O`
both; unbracketed words are not marked. `same` = identical to the final labels on all labeled slots;
`(k/5)` = only k of the 5 runs gave this answer. "set in" = review round that fixed the final label
(v2 = round 2, v3 = consistency rulings). Rows are grouped by how many of the 4 models (prompt v2) agree with
the final labels, then sorted by number of recordings.

### 0 of 4 models agree with the final labels (9 phrases, 1,052 recordings)

| phrase | labels | rec. | final labels | set in | gpt-5.4 | gpt-4.1 | ds-v4-pro | ds-flash |
|---|---|---:|---|---|---|---|---|---|
| resume | activate/music/none | 137 | [resume]A+O | v2 | [resume]A | [resume]A | [resume]A | [resume]A |
| make the music softer | decrease/volume/none | 133 | make the [music]O [softer]A+O | v2 | make the music [softer]A+O | make the music [softer]A+O | make the music [softer]A+O | make the music [softer]A+O |
| make the music louder | increase/volume/none | 130 | make the [music]O [louder]A+O | v3 | make the music [louder]A+O | make the music [louder]A+O | make the music [louder]A+O | make the music [louder]A+O |
| decrease sound levels | decrease/volume/none | 123 | [decrease]A [sound]O levels | v2 | [decrease]A [sound]O [levels]O | [decrease]A [sound]O [levels]O (4/5) | [decrease]A [sound]O [levels]O | [decrease]A [sound]O [levels]O |
| it's too loud turn it down | decrease/volume/none | 121 | it's too loud turn it [down]A+O | v3 | it's too [loud]O turn it [down]A | it's too [loud]O turn it [down]A | it's too [loud]O turn it [down]A | it's too [loud]O turn it [down]A |
| stop | deactivate/music/none | 119 | [stop]A+O | v2 | [stop]A | [stop]A | [stop]A | [stop]A |
| set my device to chinese | change language/Chinese/none | 115 | [set]A my device to [chinese]A+O | v2 | set my device to [chinese]O | [set]A my device to [chinese]O | [set]A my [device]A to [chinese]O | [set]A my device to [chinese]O |
| open language settings | change language/none/none | 110 | open [language]A settings | v3 | open [language]A [settings]A | open language settings | [open]A [language]A settings | [open]A language settings |
| pause | deactivate/music/none | 64 | [pause]A+O | v2 | [pause]A | [pause]A | [pause]A | [pause]A |

### 1 of 4 models agree with the final labels (3 phrases, 368 recordings)

| phrase | labels | rec. | final labels | set in | gpt-5.4 | gpt-4.1 | ds-v4-pro | ds-flash |
|---|---|---:|---|---|---|---|---|---|
| heat up | increase/heat/none | 124 | [heat]O [up]A | v3 | [heat]A+O [up]A | [heat]A+O [up]A | [heat]A+O [up]A | same |
| i need volume | increase/volume/none | 124 | i [need]A [volume]O | v2 | i need [volume]O | i need [volume]O | same (3/5) | i need [volume]O |
| i can't hear that | increase/volume/none | 120 | i [can't]A [hear]A+O that | v2 | i can't [hear]A that | i can't [hear]A+O that | same | i can't hear that |

### 2 of 4 models agree with the final labels (10 phrases, 1,182 recordings)

| phrase | labels | rec. | final labels | set in | gpt-5.4 | gpt-4.1 | ds-v4-pro | ds-flash |
|---|---|---:|---|---|---|---|---|---|
| play | activate/music/none | 124 | [play]A+O | v2 | [play]A | [play]A | same | same |
| far too quiet | increase/volume/none | 123 | far [too]A [quiet]A+O | v2 | far too [quiet]A+O | same | same | [far]A [too]A [quiet]A+O |
| far too loud | decrease/volume/none | 120 | far [too]A [loud]A+O | v2 | far too [loud]A+O | same | same | [far]A too [loud]A+O (3/5) |
| go get me some juice | bring/juice/none | 119 | go [get]A me some [juice]O | v2 | same | same | [go]A [get]A me some [juice]O | [go]A [get]A me some [juice]O |
| go get me my shoes | bring/shoes/none | 118 | go [get]A me my [shoes]O | v2 | same | same | [go]A [get]A me my [shoes]O (4/5) | [go]A [get]A me my [shoes]O (3/5) |
| too quiet | increase/volume/none | 118 | [too]A [quiet]A+O | v2 | too [quiet]A+O (4/5) | too [quiet]A+O | same (3/5) | same |
| go get me my socks | bring/socks/none | 117 | go [get]A me my [socks]O | v2 | same | same | [go]A [get]A me my [socks]O | [go]A [get]A me my [socks]O |
| use a different language | change language/none/none | 117 | [use]A a different [language]A | v2 | use a [different]A [language]A | same | same | [use]A a [different]A [language]A |
| allow a different language | change language/none/none | 116 | [allow]A a different [language]A | v2 | allow a [different]A [language]A | same | same | [allow]A a [different]A [language]A (3/5) |
| language settings | change language/none/none | 110 | [language]A settings | v2 | same | same | [language]A [settings]A | language settings (3/5) |

### 3 of 4 models agree with the final labels (30 phrases, 3,552 recordings)

| phrase | labels | rec. | final labels | set in | gpt-5.4 | gpt-4.1 | ds-v4-pro | ds-flash |
|---|---|---:|---|---|---|---|---|---|
| put on the music | activate/music/none | 138 | put [on]A the [music]O | v2 | same | same | [put]A [on]A the [music]O | same |
| turn up the temperature | increase/heat/none | 133 | turn [up]A the [temperature]O | v2 | same | same | [turn]A [up]A the [temperature]O | same |
| turn down the temperature | decrease/heat/none | 130 | turn [down]A the [temperature]O | v2 | same | same | [turn]A [down]A the [temperature]O (4/5) | same |
| i couldn't hear anything turn up the volume | increase/volume/none | 126 | i couldn't hear anything turn [up]A the [volume]O | v2 | same | same | i couldn't hear anything [turn]A [up]A the [volume]O | same |
| turn up the bathroom temperature | increase/heat/washroom | 125 | turn [up]A the [bathroom]L [temperature]O | v2 | same | same | [turn]A [up]A the [bathroom]L [temperature]O | same |
| turn up the temperature in the bedroom | increase/heat/bedroom | 125 | turn [up]A the [temperature]O in the [bedroom]L | v2 | same | same | [turn]A [up]A the [temperature]O in the [bedroom]L | same |
| turn it down | decrease/volume/none | 123 | turn it [down]A+O | v2 | same | turn it [down]A (4/5) | same | same |
| turn up the heat in the kitchen | increase/heat/kitchen | 122 | turn [up]A the [heat]O in the [kitchen]L | v2 | same | same | [turn]A [up]A the [heat]O in the [kitchen]L (4/5) | same |
| turn the bedroom heat up | increase/heat/bedroom | 121 | turn the [bedroom]L [heat]O [up]A | v2 | same | same | [turn]A the [bedroom]L [heat]O [up]A (4/5) | same |
| set language to chinese | change language/Chinese/none | 120 | [set]A [language]A to [chinese]O | v2 | set [language]A to [chinese]O | same | same | same |
| turn down the bathroom temperature | decrease/heat/washroom | 120 | turn [down]A the [bathroom]L [temperature]O | v2 | same | same | [turn]A [down]A the [bathroom]L [temperature]O (4/5) | same |
| turn down the temperature in the bedroom | decrease/heat/bedroom | 119 | turn [down]A the [temperature]O in the [bedroom]L | v2 | same | same | [turn]A [down]A the [temperature]O in the [bedroom]L | same |
| this video sound is too low turn up the volume | increase/volume/none | 118 | this video sound is too low turn [up]A the [volume]O | v2 | same | same | same | this video sound is too low [turn]A [up]A the [volume]O |
| turn up the temperature in the kitchen | increase/heat/kitchen | 118 | turn [up]A the [temperature]O in the [kitchen]L | v2 | same | same | [turn]A [up]A the [temperature]O in the [kitchen]L | same |
| set language to korean | change language/Korean/none | 117 | [set]A [language]A to [korean]O | v2 | set [language]A to [korean]O | same | same | same |
| too loud | decrease/volume/none | 117 | [too]A [loud]A+O | v2 | too [loud]A+O | same (3/5) | same (4/5) | same |
| set language to german | change language/German/none | 116 | [set]A [language]A to [german]O | v2 | set [language]A to [german]O | same | same | same |
| turn up the heat in the washroom | increase/heat/washroom | 116 | turn [up]A the [heat]O in the [washroom]L | v2 | same | same | [turn]A [up]A the [heat]O in the [washroom]L | same |
| set my phone's language to german | change language/German/none | 115 | [set]A my phone's [language]A to [german]O | v2 | set my phone's [language]A to [german]O (3/5) | same | same | same |
| turn up the washroom temperature | increase/heat/washroom | 115 | turn [up]A the [washroom]L [temperature]O | v2 | same | same | [turn]A [up]A the [washroom]L [temperature]O | same |
| switch languages | change language/none/none | 114 | [switch]A [languages]A | v2 | switch [languages]A | same | same | same |
| turn down the heat in the bathroom | decrease/heat/washroom | 114 | turn [down]A the [heat]O in the [bathroom]L | v2 | same | same | [turn]A [down]A the [heat]O in the [bathroom]L | same |
| turn down the heat in the washroom | decrease/heat/washroom | 114 | turn [down]A the [heat]O in the [washroom]L | v2 | same | same | [turn]A [down]A the [heat]O in the [washroom]L | same |
| turn down the temperature in the kitchen | decrease/heat/kitchen | 114 | turn [down]A the [temperature]O in the [kitchen]L | v2 | same | same | [turn]A [down]A the [temperature]O in the [kitchen]L | same |
| set language to english | change language/English/none | 113 | [set]A [language]A to [english]O | v2 | set [language]A to [english]O | same | same | same |
| set the language | change language/none/none | 111 | [set]A the [language]A | v2 | set the [language]A | same | same | same |
| turn down the heat in the kitchen | decrease/heat/kitchen | 111 | turn [down]A the [heat]O in the [kitchen]L | v2 | same | same | [turn]A [down]A the [heat]O in the [kitchen]L | same |
| turn up the heat in the bathroom | increase/heat/washroom | 110 | turn [up]A the [heat]O in the [bathroom]L | v2 | same | same | [turn]A [up]A the [heat]O in the [bathroom]L | same |
| turn down the bedroom heat | decrease/heat/bedroom | 109 | turn [down]A the [bedroom]L [heat]O | v2 | same | same | [turn]A [down]A the [bedroom]L [heat]O | same |
| go get the newspaper | bring/newspaper/none | 108 | go [get]A the [newspaper]O | v2 | same | same | same (4/5) | [go]A [get]A the [newspaper]O |

To change a label: edit `annotations/slot_lexicon.yaml` / `overrides.yaml` or add a decision file, then run
`build_phrase_annotations.py` (see `annotations/manual_slot_review/INSTRUCTIONS.md`) →
`run_pipeline.py --subset full --stages build qc` (no re-alignment needed) → `llm_slot_matching.py compare`.
