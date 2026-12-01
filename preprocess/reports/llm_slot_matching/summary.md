# LLM phrase -> slot matching: agreement

Exact match is per (phrase, slot) for slots whose label is not `none`. Token κ is Cohen's kappa over every token of those (phrase, slot) pairs (marked / not marked). Recording-weighted = share of the 30,043 recordings whose phrase matches.

## deepseek / deepseek-flash

- prompt v1 (sha256 `de740c9d4724`), request params `{"model": "deepseek-flash", "temperature": 0.0, "seed": 533, "response_format": {"type": "json_object"}, "reasoning_effort": "none", "max_tokens": 300}`
- 248 phrases × 5 runs; valid responses 1240/1240
- served model(s): {'deepseek-flash': 1240}; distinct system_fingerprints: 1
- run-to-run: all 5 runs identical for **235/248** phrases (action 238, object 241, location 248); no majority (tie / no valid answer): 1

| slot | (phrase, slot) pairs | exact match vs rules | recording-weighted | token κ vs rules |
|---|---:|---:|---:|---:|
| action | 248 | 89.9% | 90.2% | 0.931 |
| object | 237 | 93.2% | 93.3% | 0.953 |
| location | 97 | 100.0% | 100.0% | 1.000 |
| all | 582 | 93.0% | 93.1% | 0.951 |

### Disagreements with the rules (majority answer)

| phrase | labels | conf. | rules | LLM majority | runs agreeing |
|---|---|---|---|---|---:|
| resume | activate/music/none | shared | [resume]A+O | [resume]A | 100% |
| make the music softer | decrease/volume/none | shared | make the music [softer]A+O | [make]A the [music]O [softer]A | 100% |
| make the music louder | increase/volume/none | shared | make the music [louder]A+O | [make]A the [music]O [louder]A | 100% |
| make it louder | increase/volume/none | shared | make it [louder]A+O | [make]A [it]O [louder]A+O | 80% |
| that's too loud | decrease/volume/none | pragmatic | that's [too]A [loud]A+O | that's [too]A [loud]O | 100% |
| louder phone | increase/volume/none | shared | [louder]A+O phone | [louder]A+O [phone]O | 100% |
| heat up | increase/heat/none | explicit | [heat]O [up]A | [heat]A+O [up]A | 80% |
| play | activate/music/none | shared | [play]A+O | [play]A | 100% |
| decrease audio volume | decrease/volume/none | explicit | [decrease]A [audio]O [volume]O | [decrease]A audio [volume]O | 100% |
| far too quiet | increase/volume/none | pragmatic | far [too]A [quiet]A+O | far too quiet | 60% |
| reduce audio volume | decrease/volume/none | explicit | [reduce]A [audio]O [volume]O | [reduce]A audio [volume]O | 80% |
| that's too quiet | increase/volume/none | pragmatic | that's [too]A [quiet]A+O | that's too quiet | 100% |
| far too loud | decrease/volume/none | pragmatic | far [too]A [loud]A+O | far too loud | 80% |
| i can't hear that | increase/volume/none | pragmatic | i [can't]A [hear]A+O that | i can't hear that | 80% |
| stop | deactivate/music/none | shared | [stop]A+O | [stop]A | 100% |
| kitchen heat up | increase/heat/kitchen | explicit | [kitchen]L [heat]O [up]A | [kitchen]L [heat]A+O [up]A | 100% |
| make it hotter | increase/heat/none | shared | make it [hotter]A+O | [make]A it [hotter]A+O | 100% |
| this video sound is too low turn up the volume | increase/volume/none | explicit | this video [sound]O is too low [turn]A [up]A the [volume]O | this video sound is too low [turn]A [up]A the [volume]O | 100% |
| too quiet | increase/volume/none | pragmatic | [too]A [quiet]A+O | [too]A [quiet]O | 100% |
| make it cooler | decrease/heat/none | shared | make it [cooler]A+O | [make]A it [cooler]A+O | 80% |
| ok now switch the main language to chinese | change language/Chinese/none | explicit | ok now [switch]A the main [language]A to [chinese]O | ok now [switch]A the main language [to]A [chinese]A+O | 100% |
| too loud | decrease/volume/none | pragmatic | [too]A [loud]A+O | [too]A [loud]O | 100% |
| make it quieter | decrease/volume/none | shared | make it [quieter]A+O | [make]A it [quieter]A+O | 100% |
| change system language | change language/none/none | explicit | [change]A system [language]A | [change]A [system]A [language]A | 100% |
| set my device to chinese | change language/Chinese/none | explicit | [set]A my device to [chinese]O | [set]A my device to [chinese]A+O | 60% |
| i need to practice my chinese switch the language | change language/Chinese/none | explicit | i need to practice my [chinese]O [switch]A the [language]A | (no majority) | 40% |
| ok now switch the main language to english | change language/English/none | explicit | ok now [switch]A the main [language]A to [english]O | ok now [switch]A the main language [to]A [english]A+O | 80% |
| set my phone's language to korean | change language/Korean/none | explicit | [set]A my phone's [language]A to [korean]O | [set]A my [phone's]A [language]A to [korean]O | 100% |
| ok now switch the main language to korean | change language/Korean/none | explicit | ok now [switch]A the main [language]A to [korean]O | ok now [switch]A the main language [to]A [korean]O | 60% |
| open language settings | change language/none/none | explicit | [open]A [language]A [settings]A | [open]A [language]A settings | 100% |
| i need to practice my korean switch the language | change language/Korean/none | explicit | i need to practice my [korean]O [switch]A the [language]A | i need to practice my [korean]O [switch]A the language | 100% |
| ok now switch the main language to german | change language/German/none | explicit | ok now [switch]A the main [language]A to [german]O | ok now [switch]A the main language [to]A [german]O | 100% |
| pause | deactivate/music/none | shared | [pause]A+O | [pause]A | 100% |

## deepseek / deepseek-v4-pro

- prompt v1 (sha256 `de740c9d4724`), request params `{"model": "deepseek-v4-pro", "temperature": 0.0, "seed": 533, "response_format": {"type": "json_object"}, "reasoning_effort": "none", "max_tokens": 300}`
- 248 phrases × 5 runs; valid responses 1240/1240
- served model(s): {'deepseek-v4-pro': 1240}; distinct system_fingerprints: 1
- run-to-run: all 5 runs identical for **235/248** phrases (action 240, object 243, location 248); no majority (tie / no valid answer): 0

| slot | (phrase, slot) pairs | exact match vs rules | recording-weighted | token κ vs rules |
|---|---:|---:|---:|---:|
| action | 248 | 89.5% | 89.9% | 0.946 |
| object | 237 | 88.6% | 88.6% | 0.925 |
| location | 97 | 100.0% | 100.0% | 1.000 |
| all | 582 | 90.9% | 91.1% | 0.949 |

### Disagreements with the rules (majority answer)

| phrase | labels | conf. | rules | LLM majority | runs agreeing |
|---|---|---|---|---|---:|
| resume | activate/music/none | shared | [resume]A+O | [resume]A | 100% |
| make the music softer | decrease/volume/none | shared | make the music [softer]A+O | [make]A the music [softer]A | 100% |
| quieter | decrease/volume/none | shared | [quieter]A+O | [quieter]A | 100% |
| louder please | increase/volume/none | shared | [louder]A+O please | [louder]A please | 100% |
| make the music louder | increase/volume/none | shared | make the music [louder]A+O | [make]A the music [louder]A | 80% |
| make it louder | increase/volume/none | shared | make it [louder]A+O | [make]A it [louder]A | 100% |
| that's too loud | decrease/volume/none | pragmatic | that's [too]A [loud]A+O | that's [too]A [loud]A | 100% |
| louder | increase/volume/none | shared | [louder]A+O | [louder]A | 100% |
| louder phone | increase/volume/none | shared | [louder]A+O phone | [louder]A phone | 100% |
| heat up | increase/heat/none | explicit | [heat]O [up]A | [heat]A+O up | 100% |
| i need volume | increase/volume/none | pragmatic | i [need]A [volume]O | i need [volume]O | 80% |
| play | activate/music/none | shared | [play]A+O | [play]A | 100% |
| decrease audio volume | decrease/volume/none | explicit | [decrease]A [audio]O [volume]O | [decrease]A audio [volume]O | 100% |
| far too quiet | increase/volume/none | pragmatic | far [too]A [quiet]A+O | [far]A [too]A [quiet]A | 100% |
| increase the sound volume | increase/volume/none | explicit | [increase]A the [sound]O [volume]O | [increase]A the sound [volume]O | 60% |
| reduce audio volume | decrease/volume/none | explicit | [reduce]A [audio]O [volume]O | [reduce]A audio [volume]O | 100% |
| that's too quiet | increase/volume/none | pragmatic | that's [too]A [quiet]A+O | that's [too]A [quiet]A | 100% |
| it's too loud turn it down | decrease/volume/none | shared | it's too [loud]O [turn]A it [down]A | it's too loud [turn]A it [down]A | 100% |
| far too loud | decrease/volume/none | pragmatic | far [too]A [loud]A+O | [far]A [too]A [loud]A | 100% |
| i can't hear that | increase/volume/none | pragmatic | i [can't]A [hear]A+O that | i [can't]A [hear]A that | 100% |
| bedroom heat up | increase/heat/bedroom | explicit | [bedroom]L [heat]O [up]A | [bedroom]L [heat]A+O [up]A | 100% |
| stop | deactivate/music/none | shared | [stop]A+O | [stop]A | 100% |
| kitchen heat up | increase/heat/kitchen | explicit | [kitchen]L [heat]O [up]A | [kitchen]L [heat]A+O [up]A | 100% |
| make it hotter | increase/heat/none | shared | make it [hotter]A+O | [make]A it [hotter]A+O | 60% |
| this video sound is too low turn up the volume | increase/volume/none | explicit | this video [sound]O is too low [turn]A [up]A the [volume]O | this video sound is too low [turn]A [up]A the [volume]O | 100% |
| too quiet | increase/volume/none | pragmatic | [too]A [quiet]A+O | [too]A [quiet]A | 100% |
| make it cooler | decrease/heat/none | shared | make it [cooler]A+O | [make]A it [cooler]A | 100% |
| ok now switch the main language to chinese | change language/Chinese/none | explicit | ok now [switch]A the main [language]A to [chinese]O | ok now [switch]A the main [language]A [to]A [chinese]O | 100% |
| too loud | decrease/volume/none | pragmatic | [too]A [loud]A+O | [too]A [loud]A | 100% |
| make it quieter | decrease/volume/none | shared | make it [quieter]A+O | [make]A it [quieter]A | 100% |
| change system language | change language/none/none | explicit | [change]A system [language]A | [change]A [system]A [language]A | 100% |
| set my phone's language to german | change language/German/none | explicit | [set]A my phone's [language]A to [german]O | [set]A my phone's [language]A [to]A [german]O | 100% |
| i need to practice my chinese switch the language | change language/Chinese/none | explicit | i need to practice my [chinese]O [switch]A the [language]A | i need to practice my [chinese]O [switch]A the [language]O | 60% |
| switch the language | change language/none/none | explicit | [switch]A the [language]A | [switch]A [the]A [language]A | 80% |
| i need to practice my english switch the language | change language/English/none | explicit | i need to practice my [english]O [switch]A the [language]A | i need to practice my [english]O [switch]A the [language]O | 100% |
| ok now switch the main language to english | change language/English/none | explicit | ok now [switch]A the main [language]A to [english]O | ok now [switch]A the main [language]A [to]A [english]O | 100% |
| set my phone's language to korean | change language/Korean/none | explicit | [set]A my phone's [language]A to [korean]O | [set]A my phone's [language]A [to]A [korean]O | 100% |
| ok now switch the main language to korean | change language/Korean/none | explicit | ok now [switch]A the main [language]A to [korean]O | ok now [switch]A the main [language]A [to]A [korean]O | 100% |
| set my phone's language to chinese | change language/Chinese/none | explicit | [set]A my phone's [language]A to [chinese]O | [set]A my phone's [language]A [to]A [chinese]O | 100% |
| i need to practice my german switch the language | change language/German/none | explicit | i need to practice my [german]O [switch]A the [language]A | i need to practice my [german]O [switch]A the language | 80% |
| set my phone's language to english | change language/English/none | explicit | [set]A my phone's [language]A to [english]O | [set]A my phone's [language]A [to]A [english]O | 100% |
| i need to practice my korean switch the language | change language/Korean/none | explicit | i need to practice my [korean]O [switch]A the [language]A | i need to practice my [korean]O [switch]A the language | 100% |
| ok now switch the main language to german | change language/German/none | explicit | ok now [switch]A the main [language]A to [german]O | ok now [switch]A the main [language]A [to]A [german]O | 100% |
| pause | deactivate/music/none | shared | [pause]A+O | [pause]A | 100% |

## openai / gpt-4.1-2025-04-14

- prompt v1 (sha256 `de740c9d4724`), request params `{"model": "gpt-4.1-2025-04-14", "temperature": 0.0, "seed": 533, "response_format": {"type": "json_object"}, "max_completion_tokens": 300}`
- 248 phrases × 5 runs; valid responses 1240/1240
- served model(s): {'gpt-4.1-2025-04-14': 1240}; distinct system_fingerprints: 16
- run-to-run: all 5 runs identical for **223/248** phrases (action 243, object 230, location 245); no majority (tie / no valid answer): 0

| slot | (phrase, slot) pairs | exact match vs rules | recording-weighted | token κ vs rules |
|---|---:|---:|---:|---:|
| action | 248 | 92.7% | 92.8% | 0.960 |
| object | 237 | 82.7% | 82.7% | 0.882 |
| location | 97 | 97.9% | 98.0% | 0.987 |
| all | 582 | 89.5% | 89.5% | 0.939 |

### Disagreements with the rules (majority answer)

| phrase | labels | conf. | rules | LLM majority | runs agreeing |
|---|---|---|---|---|---:|
| resume | activate/music/none | shared | [resume]A+O | [resume]A | 100% |
| make the music softer | decrease/volume/none | shared | make the music [softer]A+O | [make]A the music [softer]A | 100% |
| turn up the temperature | increase/heat/none | explicit | [turn]A [up]A the [temperature]O | [turn]A [up]A the temperature | 100% |
| decrease the temperature in the bedroom | decrease/heat/bedroom | explicit | [decrease]A the [temperature]O in the [bedroom]L | [decrease]A the temperature in the [bedroom]L | 80% |
| louder please | increase/volume/none | shared | [louder]A+O please | [louder]A please | 80% |
| make the music louder | increase/volume/none | shared | make the music [louder]A+O | [make]A the music [louder]A | 100% |
| turn down the temperature | decrease/heat/none | explicit | [turn]A [down]A the [temperature]O | [turn]A [down]A the temperature | 100% |
| make it louder | increase/volume/none | shared | make it [louder]A+O | [make]A it [louder]A | 100% |
| that's too loud | decrease/volume/none | pragmatic | that's [too]A [loud]A+O | that's [too]A [loud]A | 100% |
| louder phone | increase/volume/none | shared | [louder]A+O phone | [louder]A phone | 100% |
| increase the temperature in the bathroom | increase/heat/washroom | explicit | [increase]A the [temperature]O in the [bathroom]L | [increase]A the temperature in the [bathroom]L | 100% |
| increase the temperature in the bedroom | increase/heat/bedroom | explicit | [increase]A the [temperature]O in the [bedroom]L | [increase]A the temperature in the [bedroom]L | 100% |
| turn up the bathroom temperature | increase/heat/washroom | explicit | [turn]A [up]A the [bathroom]L [temperature]O | [turn]A [up]A the [bathroom]L temperature | 60% |
| turn up the temperature in the bedroom | increase/heat/bedroom | explicit | [turn]A [up]A the [temperature]O in the [bedroom]L | [turn]A [up]A the temperature in the [bedroom]L | 80% |
| decrease the temperature | decrease/heat/none | explicit | [decrease]A the [temperature]O | [decrease]A the temperature | 100% |
| heat up | increase/heat/none | explicit | [heat]O [up]A | [heat]A+O [up]A | 100% |
| i need volume | increase/volume/none | pragmatic | i [need]A [volume]O | i need [volume]O | 100% |
| play | activate/music/none | shared | [play]A+O | [play]A | 100% |
| decrease audio volume | decrease/volume/none | explicit | [decrease]A [audio]O [volume]O | [decrease]A audio [volume]O | 100% |
| far too quiet | increase/volume/none | pragmatic | far [too]A [quiet]A+O | [far]A [too]A quiet | 100% |
| increase the sound | increase/volume/none | explicit | [increase]A the [sound]O | [increase]A the sound | 100% |
| increase the sound volume | increase/volume/none | explicit | [increase]A the [sound]O [volume]O | [increase]A the sound [volume]O | 100% |
| increase the temperature | increase/heat/none | explicit | [increase]A the [temperature]O | [increase]A the temperature | 80% |
| reduce audio volume | decrease/volume/none | explicit | [reduce]A [audio]O [volume]O | [reduce]A audio [volume]O | 100% |
| that's too quiet | increase/volume/none | pragmatic | that's [too]A [quiet]A+O | that's [too]A [quiet]O | 60% |
| turn the temperature up in the washroom | increase/heat/washroom | explicit | [turn]A the [temperature]O [up]A in the [washroom]L | [turn]A the temperature [up]A in the [washroom]L | 100% |
| it's too loud turn it down | decrease/volume/none | shared | it's too [loud]O [turn]A it [down]A | it's too loud [turn]A it [down]A | 100% |
| far too loud | decrease/volume/none | pragmatic | far [too]A [loud]A+O | [far]A [too]A [loud]A | 80% |
| i can't hear that | increase/volume/none | pragmatic | i [can't]A [hear]A+O that | i can't hear that | 100% |
| turn down the bathroom temperature | decrease/heat/washroom | explicit | [turn]A [down]A the [bathroom]L [temperature]O | [turn]A [down]A the [bathroom]L temperature | 100% |
| decrease the temperature in the washroom | decrease/heat/washroom | explicit | [decrease]A the [temperature]O in the [washroom]L | [decrease]A the temperature in the [washroom]L | 100% |
| go get me some juice | bring/juice/none | explicit | [go]A [get]A me some [juice]O | go [get]A me some [juice]O | 100% |
| stop | deactivate/music/none | shared | [stop]A+O | [stop]A | 100% |
| turn down the temperature in the bedroom | decrease/heat/bedroom | explicit | [turn]A [down]A the [temperature]O in the [bedroom]L | [turn]A [down]A the temperature in the [bedroom]L | 100% |
| go get me my shoes | bring/shoes/none | explicit | [go]A [get]A me my [shoes]O | go [get]A me my [shoes]O | 100% |
| kitchen heat up | increase/heat/kitchen | explicit | [kitchen]L [heat]O [up]A | [kitchen]L [heat]A+O [up]A | 80% |
| make it hotter | increase/heat/none | shared | make it [hotter]A+O | [make]A it [hotter]A+O | 100% |
| this video sound is too low turn up the volume | increase/volume/none | explicit | this video [sound]O is too low [turn]A [up]A the [volume]O | this video sound is too low [turn]A [up]A the [volume]O | 100% |
| too quiet | increase/volume/none | pragmatic | [too]A [quiet]A+O | [too]A quiet | 80% |
| decrease the temperature in the bathroom | decrease/heat/washroom | explicit | [decrease]A the [temperature]O in the [bathroom]L | [decrease]A the temperature in the [bathroom]L | 100% |
| go get me my socks | bring/socks/none | explicit | [go]A [get]A me my [socks]O | go [get]A me my [socks]O | 100% |
| make it cooler | decrease/heat/none | shared | make it [cooler]A+O | make it [cooler]A | 60% |
| too loud | decrease/volume/none | pragmatic | [too]A [loud]A+O | [too]A [loud]A | 100% |
| make it quieter | decrease/volume/none | shared | make it [quieter]A+O | [make]A it [quieter]A | 100% |
| turn the heat down in the bathroom | decrease/heat/washroom | explicit | [turn]A the [heat]O [down]A in the [bathroom]L | [turn]A the [heat]O [down]A in the bathroom | 60% |
| turn the temperature in the bedroom down | decrease/heat/bedroom | explicit | [turn]A the [temperature]O in the [bedroom]L [down]A | [turn]A the temperature in the [bedroom]L [down]A | 60% |
| turn down the heat in the bathroom | decrease/heat/washroom | explicit | [turn]A [down]A the [heat]O in the [bathroom]L | [turn]A [down]A the [heat]O in the bathroom | 100% |
| turn down the washroom temperature | decrease/heat/washroom | explicit | [turn]A [down]A the [washroom]L [temperature]O | [turn]A [down]A the [washroom]L temperature | 60% |
| turn the temperature up in the bathroom | increase/heat/washroom | explicit | [turn]A the [temperature]O [up]A in the [bathroom]L | [turn]A the temperature [up]A in the [bathroom]L | 100% |
| open language settings | change language/none/none | explicit | [open]A [language]A [settings]A | [open]A [language]A settings | 100% |
| go get the newspaper | bring/newspaper/none | explicit | [go]A [get]A the [newspaper]O | go [get]A the [newspaper]O | 100% |
| turn the temperature down in the bathroom | decrease/heat/washroom | explicit | [turn]A the [temperature]O [down]A in the [bathroom]L | [turn]A the temperature [down]A in the [bathroom]L | 100% |
| pause | deactivate/music/none | shared | [pause]A+O | [pause]A | 100% |

## openai / gpt-5.4-2026-03-05

- prompt v1 (sha256 `de740c9d4724`), request params `{"model": "gpt-5.4-2026-03-05", "temperature": 0.0, "seed": 533, "response_format": {"type": "json_object"}, "reasoning_effort": "none", "max_completion_tokens": 300}`
- 248 phrases × 5 runs; valid responses 1240/1240
- served model(s): {'gpt-5.4-2026-03-05': 1240}; distinct system_fingerprints: 0
- run-to-run: all 5 runs identical for **236/248** phrases (action 240, object 243, location 248); no majority (tie / no valid answer): 0

| slot | (phrase, slot) pairs | exact match vs rules | recording-weighted | token κ vs rules |
|---|---:|---:|---:|---:|
| action | 248 | 94.8% | 94.7% | 0.974 |
| object | 237 | 94.5% | 94.7% | 0.965 |
| location | 97 | 100.0% | 100.0% | 1.000 |
| all | 582 | 95.5% | 95.6% | 0.975 |

### Disagreements with the rules (majority answer)

| phrase | labels | conf. | rules | LLM majority | runs agreeing |
|---|---|---|---|---|---:|
| make the music softer | decrease/volume/none | shared | make the music [softer]A+O | [make]A the [music]O [softer]A+O | 100% |
| increase the temperature in the washroom | increase/heat/washroom | explicit | [increase]A the [temperature]O in the [washroom]L | [increase]A+O the [temperature]O in the [washroom]L | 100% |
| make the music louder | increase/volume/none | shared | make the music [louder]A+O | [make]A the [music]O [louder]A+O | 100% |
| turn down the temperature | decrease/heat/none | explicit | [turn]A [down]A the [temperature]O | turn [down]A the [temperature]O | 80% |
| turn sound down | decrease/volume/none | explicit | [turn]A [sound]O [down]A | turn [sound]O [down]A | 100% |
| heat up | increase/heat/none | explicit | [heat]O [up]A | [heat]A+O [up]A | 100% |
| i need volume | increase/volume/none | pragmatic | i [need]A [volume]O | i need [volume]O | 100% |
| decrease audio volume | decrease/volume/none | explicit | [decrease]A [audio]O [volume]O | [decrease]A audio [volume]O | 80% |
| far too quiet | increase/volume/none | pragmatic | far [too]A [quiet]A+O | [far]A [too]A [quiet]A+O | 80% |
| reduce audio volume | decrease/volume/none | explicit | [reduce]A [audio]O [volume]O | [reduce]A audio [volume]O | 100% |
| it's too loud turn it down | decrease/volume/none | shared | it's too [loud]O [turn]A it [down]A | it's too [loud]O [turn]A it [down]A+O | 100% |
| turn the sound up | increase/volume/none | explicit | [turn]A the [sound]O [up]A | [turn]A the [sound]O [up]A+O | 100% |
| far too loud | decrease/volume/none | pragmatic | far [too]A [loud]A+O | [far]A [too]A [loud]A+O | 100% |
| turn sound up | increase/volume/none | explicit | [turn]A [sound]O [up]A | [turn]A [sound]O [up]A+O | 100% |
| stop | deactivate/music/none | shared | [stop]A+O | [stop]A | 100% |
| kitchen heat up | increase/heat/kitchen | explicit | [kitchen]L [heat]O [up]A | [kitchen]L [heat]A+O [up]A | 100% |
| make it hotter | increase/heat/none | shared | make it [hotter]A+O | [make]O it [hotter]A+O | 60% |
| too quiet | increase/volume/none | pragmatic | [too]A [quiet]A+O | [too]A [quiet]A | 100% |
| turn the bedroom heat down | decrease/heat/bedroom | explicit | [turn]A the [bedroom]L [heat]O [down]A | turn the [bedroom]L [heat]O [down]A | 100% |
| too loud | decrease/volume/none | pragmatic | [too]A [loud]A+O | [too]O [loud]A+O | 100% |
| set my device to chinese | change language/Chinese/none | explicit | [set]A my device to [chinese]O | [set]A my device to [chinese]A+O | 100% |
| ok now switch the main language to english | change language/English/none | explicit | ok now [switch]A the main [language]A to [english]O | ok now [switch]A the main [language]A to [english]A+O | 60% |
| pause | deactivate/music/none | shared | [pause]A+O | [pause]A | 100% |

## Between models (majority answers, labeled slots)

| A | B | exact match (phrase, slot) | phrases fully identical | token κ |
|---|---|---:|---:|---:|
| deepseek / deepseek-flash | deepseek / deepseek-v4-pro | 93.1% | 213/248 | 0.953 |
| deepseek / deepseek-flash | openai / gpt-4.1-2025-04-14 | 90.5% | 198/248 | 0.938 |
| deepseek / deepseek-flash | openai / gpt-5.4-2026-03-05 | 92.6% | 214/248 | 0.950 |
| deepseek / deepseek-flash | rules | 93.0% | 215/248 | 0.951 |
| deepseek / deepseek-v4-pro | openai / gpt-4.1-2025-04-14 | 91.1% | 199/248 | 0.949 |
| deepseek / deepseek-v4-pro | openai / gpt-5.4-2026-03-05 | 91.2% | 204/248 | 0.947 |
| deepseek / deepseek-v4-pro | rules | 90.9% | 204/248 | 0.949 |
| openai / gpt-4.1-2025-04-14 | openai / gpt-5.4-2026-03-05 | 89.7% | 195/248 | 0.937 |
| openai / gpt-4.1-2025-04-14 | rules | 89.5% | 195/248 | 0.939 |
| openai / gpt-5.4-2026-03-05 | rules | 95.5% | 225/248 | 0.975 |

All 4 models give the identical majority answer for **177/248** phrases.
