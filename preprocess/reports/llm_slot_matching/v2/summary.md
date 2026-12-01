# LLM phrase -> slot matching: agreement

Exact match is per (phrase, slot) for slots whose label is not `none`. Token κ is Cohen's kappa over every token of those (phrase, slot) pairs (marked / not marked). Recording-weighted = share of the 30,043 recordings whose phrase matches.

## deepseek / deepseek-flash

- prompt v2 (sha256 `f92d06c70e15`), request params `{"model": "deepseek-flash", "temperature": 0.0, "seed": 533, "response_format": {"type": "json_object"}, "reasoning_effort": "none", "max_tokens": 300}`
- 248 phrases × 5 runs; valid responses 1240/1240
- served model(s): {'deepseek-flash': 1240}; distinct system_fingerprints: 1
- run-to-run: all 5 runs identical for **244/248** phrases (action 244, object 248, location 248); no majority (tie / no valid answer): 0

| slot | (phrase, slot) pairs | exact match vs rules | recording-weighted | token κ vs rules |
|---|---:|---:|---:|---:|
| action | 248 | 94.4% | 94.6% | 0.959 |
| object | 237 | 96.6% | 96.7% | 0.976 |
| location | 97 | 100.0% | 100.0% | 1.000 |
| all | 582 | 96.2% | 96.3% | 0.973 |

### Disagreements with the rules (majority answer)

| phrase | labels | conf. | rules | LLM majority | runs agreeing |
|---|---|---|---|---|---:|
| resume | activate/music/none | shared | [resume]A+O | [resume]A | 100% |
| make the music softer | decrease/volume/none | shared | make the [music]O [softer]A+O | make the music [softer]A+O | 100% |
| make the music louder | increase/volume/none | shared | make the [music]O [louder]A+O | make the music [louder]A+O | 100% |
| i need volume | increase/volume/none | pragmatic | i [need]A [volume]O | i need [volume]O | 100% |
| decrease sound levels | decrease/volume/none | explicit | [decrease]A [sound]O levels | [decrease]A [sound]O [levels]O | 100% |
| far too quiet | increase/volume/none | pragmatic | far [too]A [quiet]A+O | [far]A [too]A [quiet]A+O | 100% |
| it's too loud turn it down | decrease/volume/none | shared | it's too loud turn it [down]A+O | it's too [loud]O turn it [down]A | 100% |
| far too loud | decrease/volume/none | pragmatic | far [too]A [loud]A+O | [far]A too [loud]A+O | 60% |
| i can't hear that | increase/volume/none | pragmatic | i [can't]A [hear]A+O that | i can't hear that | 100% |
| go get me some juice | bring/juice/none | explicit | go [get]A me some [juice]O | [go]A [get]A me some [juice]O | 100% |
| stop | deactivate/music/none | shared | [stop]A+O | [stop]A | 100% |
| go get me my shoes | bring/shoes/none | explicit | go [get]A me my [shoes]O | [go]A [get]A me my [shoes]O | 60% |
| this video sound is too low turn up the volume | increase/volume/none | explicit | this video sound is too low turn [up]A the [volume]O | this video sound is too low [turn]A [up]A the [volume]O | 100% |
| go get me my socks | bring/socks/none | explicit | go [get]A me my [socks]O | [go]A [get]A me my [socks]O | 100% |
| use a different language | change language/none/none | explicit | [use]A a different [language]A | [use]A a [different]A [language]A | 100% |
| allow a different language | change language/none/none | explicit | [allow]A a different [language]A | [allow]A a [different]A [language]A | 60% |
| set my device to chinese | change language/Chinese/none | shared | [set]A my device to [chinese]A+O | [set]A my device to [chinese]O | 100% |
| language settings | change language/none/none | explicit | [language]A settings | language settings | 60% |
| open language settings | change language/none/none | explicit | open [language]A settings | [open]A language settings | 100% |
| go get the newspaper | bring/newspaper/none | explicit | go [get]A the [newspaper]O | [go]A [get]A the [newspaper]O | 100% |
| pause | deactivate/music/none | shared | [pause]A+O | [pause]A | 100% |

## deepseek / deepseek-v4-pro

- prompt v2 (sha256 `f92d06c70e15`), request params `{"model": "deepseek-v4-pro", "temperature": 0.0, "seed": 533, "response_format": {"type": "json_object"}, "reasoning_effort": "none", "max_tokens": 300}`
- 248 phrases × 5 runs; valid responses 1240/1240
- served model(s): {'deepseek-v4-pro': 1240}; distinct system_fingerprints: 1
- run-to-run: all 5 runs identical for **231/248** phrases (action 231, object 248, location 248); no majority (tie / no valid answer): 0

| slot | (phrase, slot) pairs | exact match vs rules | recording-weighted | token κ vs rules |
|---|---:|---:|---:|---:|
| action | 248 | 89.5% | 89.7% | 0.937 |
| object | 237 | 97.0% | 97.1% | 0.978 |
| location | 97 | 100.0% | 100.0% | 1.000 |
| all | 582 | 94.3% | 94.4% | 0.964 |

### Disagreements with the rules (majority answer)

| phrase | labels | conf. | rules | LLM majority | runs agreeing |
|---|---|---|---|---|---:|
| put on the music | activate/music/none | explicit | put [on]A the [music]O | [put]A [on]A the [music]O | 100% |
| resume | activate/music/none | shared | [resume]A+O | [resume]A | 100% |
| make the music softer | decrease/volume/none | shared | make the [music]O [softer]A+O | make the music [softer]A+O | 100% |
| turn up the temperature | increase/heat/none | explicit | turn [up]A the [temperature]O | [turn]A [up]A the [temperature]O | 100% |
| make the music louder | increase/volume/none | shared | make the [music]O [louder]A+O | make the music [louder]A+O | 100% |
| turn down the temperature | decrease/heat/none | explicit | turn [down]A the [temperature]O | [turn]A [down]A the [temperature]O | 80% |
| i couldn't hear anything turn up the volume | increase/volume/none | explicit | i couldn't hear anything turn [up]A the [volume]O | i couldn't hear anything [turn]A [up]A the [volume]O | 100% |
| turn up the bathroom temperature | increase/heat/washroom | explicit | turn [up]A the [bathroom]L [temperature]O | [turn]A [up]A the [bathroom]L [temperature]O | 100% |
| turn up the temperature in the bedroom | increase/heat/bedroom | explicit | turn [up]A the [temperature]O in the [bedroom]L | [turn]A [up]A the [temperature]O in the [bedroom]L | 100% |
| heat up | increase/heat/none | explicit | [heat]O [up]A | [heat]A+O [up]A | 100% |
| decrease sound levels | decrease/volume/none | explicit | [decrease]A [sound]O levels | [decrease]A [sound]O [levels]O | 100% |
| turn up the heat in the kitchen | increase/heat/kitchen | explicit | turn [up]A the [heat]O in the [kitchen]L | [turn]A [up]A the [heat]O in the [kitchen]L | 80% |
| it's too loud turn it down | decrease/volume/none | shared | it's too loud turn it [down]A+O | it's too [loud]O turn it [down]A | 100% |
| turn the bedroom heat up | increase/heat/bedroom | explicit | turn the [bedroom]L [heat]O [up]A | [turn]A the [bedroom]L [heat]O [up]A | 80% |
| turn down the bathroom temperature | decrease/heat/washroom | explicit | turn [down]A the [bathroom]L [temperature]O | [turn]A [down]A the [bathroom]L [temperature]O | 80% |
| go get me some juice | bring/juice/none | explicit | go [get]A me some [juice]O | [go]A [get]A me some [juice]O | 100% |
| stop | deactivate/music/none | shared | [stop]A+O | [stop]A | 100% |
| turn down the temperature in the bedroom | decrease/heat/bedroom | explicit | turn [down]A the [temperature]O in the [bedroom]L | [turn]A [down]A the [temperature]O in the [bedroom]L | 100% |
| go get me my shoes | bring/shoes/none | explicit | go [get]A me my [shoes]O | [go]A [get]A me my [shoes]O | 80% |
| turn up the temperature in the kitchen | increase/heat/kitchen | explicit | turn [up]A the [temperature]O in the [kitchen]L | [turn]A [up]A the [temperature]O in the [kitchen]L | 100% |
| go get me my socks | bring/socks/none | explicit | go [get]A me my [socks]O | [go]A [get]A me my [socks]O | 100% |
| turn up the heat in the washroom | increase/heat/washroom | explicit | turn [up]A the [heat]O in the [washroom]L | [turn]A [up]A the [heat]O in the [washroom]L | 100% |
| set my device to chinese | change language/Chinese/none | shared | [set]A my device to [chinese]A+O | [set]A my [device]A to [chinese]O | 100% |
| turn up the washroom temperature | increase/heat/washroom | explicit | turn [up]A the [washroom]L [temperature]O | [turn]A [up]A the [washroom]L [temperature]O | 100% |
| turn down the heat in the bathroom | decrease/heat/washroom | explicit | turn [down]A the [heat]O in the [bathroom]L | [turn]A [down]A the [heat]O in the [bathroom]L | 100% |
| turn down the heat in the washroom | decrease/heat/washroom | explicit | turn [down]A the [heat]O in the [washroom]L | [turn]A [down]A the [heat]O in the [washroom]L | 100% |
| turn down the temperature in the kitchen | decrease/heat/kitchen | explicit | turn [down]A the [temperature]O in the [kitchen]L | [turn]A [down]A the [temperature]O in the [kitchen]L | 100% |
| turn down the heat in the kitchen | decrease/heat/kitchen | explicit | turn [down]A the [heat]O in the [kitchen]L | [turn]A [down]A the [heat]O in the [kitchen]L | 100% |
| language settings | change language/none/none | explicit | [language]A settings | [language]A [settings]A | 100% |
| open language settings | change language/none/none | explicit | open [language]A settings | [open]A [language]A settings | 100% |
| turn up the heat in the bathroom | increase/heat/washroom | explicit | turn [up]A the [heat]O in the [bathroom]L | [turn]A [up]A the [heat]O in the [bathroom]L | 100% |
| turn down the bedroom heat | decrease/heat/bedroom | explicit | turn [down]A the [bedroom]L [heat]O | [turn]A [down]A the [bedroom]L [heat]O | 100% |
| pause | deactivate/music/none | shared | [pause]A+O | [pause]A | 100% |

## openai / gpt-4.1-2025-04-14

- prompt v2 (sha256 `f92d06c70e15`), request params `{"model": "gpt-4.1-2025-04-14", "temperature": 0.0, "seed": 533, "response_format": {"type": "json_object"}, "max_completion_tokens": 300}`
- 248 phrases × 5 runs; valid responses 1240/1240
- served model(s): {'gpt-4.1-2025-04-14': 1240}; distinct system_fingerprints: 26
- run-to-run: all 5 runs identical for **242/248** phrases (action 245, object 245, location 248); no majority (tie / no valid answer): 0

| slot | (phrase, slot) pairs | exact match vs rules | recording-weighted | token κ vs rules |
|---|---:|---:|---:|---:|
| action | 248 | 97.6% | 97.6% | 0.986 |
| object | 237 | 96.2% | 96.3% | 0.973 |
| location | 97 | 100.0% | 100.0% | 1.000 |
| all | 582 | 97.4% | 97.5% | 0.983 |

### Disagreements with the rules (majority answer)

| phrase | labels | conf. | rules | LLM majority | runs agreeing |
|---|---|---|---|---|---:|
| resume | activate/music/none | shared | [resume]A+O | [resume]A | 100% |
| make the music softer | decrease/volume/none | shared | make the [music]O [softer]A+O | make the music [softer]A+O | 100% |
| make the music louder | increase/volume/none | shared | make the [music]O [louder]A+O | make the music [louder]A+O | 100% |
| heat up | increase/heat/none | explicit | [heat]O [up]A | [heat]A+O [up]A | 100% |
| i need volume | increase/volume/none | pragmatic | i [need]A [volume]O | i need [volume]O | 100% |
| play | activate/music/none | shared | [play]A+O | [play]A | 100% |
| decrease sound levels | decrease/volume/none | explicit | [decrease]A [sound]O levels | [decrease]A [sound]O [levels]O | 80% |
| turn it down | decrease/volume/none | shared | turn it [down]A+O | turn it [down]A | 80% |
| it's too loud turn it down | decrease/volume/none | shared | it's too loud turn it [down]A+O | it's too [loud]O turn it [down]A | 100% |
| i can't hear that | increase/volume/none | pragmatic | i [can't]A [hear]A+O that | i can't [hear]A+O that | 100% |
| stop | deactivate/music/none | shared | [stop]A+O | [stop]A | 100% |
| too quiet | increase/volume/none | pragmatic | [too]A [quiet]A+O | too [quiet]A+O | 100% |
| set my device to chinese | change language/Chinese/none | shared | [set]A my device to [chinese]A+O | [set]A my device to [chinese]O | 100% |
| open language settings | change language/none/none | explicit | open [language]A settings | open language settings | 100% |
| pause | deactivate/music/none | shared | [pause]A+O | [pause]A | 100% |

## openai / gpt-5.4-2026-03-05

- prompt v2 (sha256 `f92d06c70e15`), request params `{"model": "gpt-5.4-2026-03-05", "temperature": 0.0, "seed": 533, "response_format": {"type": "json_object"}, "reasoning_effort": "none", "max_completion_tokens": 300}`
- 248 phrases × 5 runs; valid responses 1240/1240
- served model(s): {'gpt-5.4-2026-03-05': 1240}; distinct system_fingerprints: 0
- run-to-run: all 5 runs identical for **245/248** phrases (action 245, object 248, location 248); no majority (tie / no valid answer): 0

| slot | (phrase, slot) pairs | exact match vs rules | recording-weighted | token κ vs rules |
|---|---:|---:|---:|---:|
| action | 248 | 92.7% | 93.0% | 0.949 |
| object | 237 | 96.2% | 96.3% | 0.973 |
| location | 97 | 100.0% | 100.0% | 1.000 |
| all | 582 | 95.4% | 95.5% | 0.967 |

### Disagreements with the rules (majority answer)

| phrase | labels | conf. | rules | LLM majority | runs agreeing |
|---|---|---|---|---|---:|
| resume | activate/music/none | shared | [resume]A+O | [resume]A | 100% |
| make the music softer | decrease/volume/none | shared | make the [music]O [softer]A+O | make the music [softer]A+O | 100% |
| make the music louder | increase/volume/none | shared | make the [music]O [louder]A+O | make the music [louder]A+O | 100% |
| heat up | increase/heat/none | explicit | [heat]O [up]A | [heat]A+O [up]A | 100% |
| i need volume | increase/volume/none | pragmatic | i [need]A [volume]O | i need [volume]O | 100% |
| play | activate/music/none | shared | [play]A+O | [play]A | 100% |
| decrease sound levels | decrease/volume/none | explicit | [decrease]A [sound]O levels | [decrease]A [sound]O [levels]O | 100% |
| far too quiet | increase/volume/none | pragmatic | far [too]A [quiet]A+O | far too [quiet]A+O | 100% |
| it's too loud turn it down | decrease/volume/none | shared | it's too loud turn it [down]A+O | it's too [loud]O turn it [down]A | 100% |
| far too loud | decrease/volume/none | pragmatic | far [too]A [loud]A+O | far too [loud]A+O | 100% |
| i can't hear that | increase/volume/none | pragmatic | i [can't]A [hear]A+O that | i can't [hear]A that | 100% |
| set language to chinese | change language/Chinese/none | explicit | [set]A [language]A to [chinese]O | set [language]A to [chinese]O | 100% |
| stop | deactivate/music/none | shared | [stop]A+O | [stop]A | 100% |
| too quiet | increase/volume/none | pragmatic | [too]A [quiet]A+O | too [quiet]A+O | 80% |
| set language to korean | change language/Korean/none | explicit | [set]A [language]A to [korean]O | set [language]A to [korean]O | 100% |
| too loud | decrease/volume/none | pragmatic | [too]A [loud]A+O | too [loud]A+O | 100% |
| use a different language | change language/none/none | explicit | [use]A a different [language]A | use a [different]A [language]A | 100% |
| allow a different language | change language/none/none | explicit | [allow]A a different [language]A | allow a [different]A [language]A | 100% |
| set language to german | change language/German/none | explicit | [set]A [language]A to [german]O | set [language]A to [german]O | 100% |
| set my device to chinese | change language/Chinese/none | shared | [set]A my device to [chinese]A+O | set my device to [chinese]O | 100% |
| set my phone's language to german | change language/German/none | explicit | [set]A my phone's [language]A to [german]O | set my phone's [language]A to [german]O | 60% |
| switch languages | change language/none/none | explicit | [switch]A [languages]A | switch [languages]A | 100% |
| set language to english | change language/English/none | explicit | [set]A [language]A to [english]O | set [language]A to [english]O | 100% |
| set the language | change language/none/none | explicit | [set]A the [language]A | set the [language]A | 100% |
| open language settings | change language/none/none | explicit | open [language]A settings | open [language]A [settings]A | 100% |
| pause | deactivate/music/none | shared | [pause]A+O | [pause]A | 100% |

## Between models (majority answers, labeled slots)

| A | B | exact match (phrase, slot) | phrases fully identical | token κ |
|---|---|---:|---:|---:|
| deepseek / deepseek-flash | deepseek / deepseek-v4-pro | 94.5% | 217/248 | 0.964 |
| deepseek / deepseek-flash | openai / gpt-4.1-2025-04-14 | 97.1% | 232/248 | 0.981 |
| deepseek / deepseek-flash | openai / gpt-5.4-2026-03-05 | 95.9% | 224/248 | 0.971 |
| deepseek / deepseek-flash | rules | 96.2% | 227/248 | 0.973 |
| deepseek / deepseek-v4-pro | openai / gpt-4.1-2025-04-14 | 94.8% | 218/248 | 0.968 |
| deepseek / deepseek-v4-pro | openai / gpt-5.4-2026-03-05 | 92.8% | 207/248 | 0.952 |
| deepseek / deepseek-v4-pro | rules | 94.3% | 215/248 | 0.964 |
| openai / gpt-4.1-2025-04-14 | openai / gpt-5.4-2026-03-05 | 97.3% | 232/248 | 0.980 |
| openai / gpt-4.1-2025-04-14 | rules | 97.4% | 233/248 | 0.983 |
| openai / gpt-5.4-2026-03-05 | rules | 95.4% | 222/248 | 0.967 |

All 4 models give the identical majority answer for **203/248** phrases.
