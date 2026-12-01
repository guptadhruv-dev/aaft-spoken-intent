# Cross-aligner agreement: MFA vs torchaudio MMS_FA

300 recordings, 1314 words. Δ = MMS − MFA boundary time; start and end boundaries pooled.
MMS_FA has 20 ms frames, MFA 10 ms, so ≤20 ms is within one MMS frame.

| group | words | mean abs Δ (ms) | median abs Δ (ms) | ≤20 ms | ≤50 ms | >100 ms |
|---|---:|---:|---:|---:|---:|---:|
| all words | 1314 | 40 | 27 | 39% | 72% | 7% |
| target words | 845 | 48 | 38 | 29% | 63% | 9% |
| non-target words | 469 | 26 | 16 | 58% | 88% | 3% |
| action | 464 | 44 | 32 | 35% | 67% | 8% |
| object | 293 | 53 | 44 | 23% | 59% | 12% |
| location | 115 | 54 | 46 | 17% | 55% | 9% |

**Systematic offset** (median signed Δ, ms): start +33, end -17.

## Largest disagreements on target words

| utt_id | phrase | word | MFA | MMS | max abs Δ (ms) |
|---|---|---|---|---|---:|
| 33facba0-455d-11e9-aa52-bf2189a03a60 | bring me my socks | socks | 0.42–1.22 | 1.15–1.66 | 731 |
| 502ed880-4548-11e9-aa52-bf2189a03a60 | turn the kitchen temperature up | up | 1.72–2.27 | 1.81–1.95 | 318 |
| cdfcd630-45e4-11e9-b578-494a5b19ab8b | play | play | 0.79–1.39 | 0.80–1.08 | 306 |
| f6d99650-4478-11e9-a9a5-5dbec3b8816a | switch off the lights in the kitchen | kitchen | 1.86–2.71 | 1.92–2.41 | 304 |
| bb973730-4515-11e9-9035-7943ec3b842a | stop | stop | 0.16–0.86 | 0.20–0.57 | 293 |
| 2d859240-447d-11e9-a9a5-5dbec3b8816a | make it cooler | cooler | 0.92–1.72 | 0.95–1.43 | 286 |
| 4c8e0250-450c-11e9-9539-7f047cfe24d1 | turn on the lamp | turn | 0.36–0.78 | 0.34–0.55 | 235 |
| b56a8a80-45e0-11e9-81ce-69b74fd7e64e | ok now switch the main language to korean | korean | 2.27–3.04 | 2.33–2.81 | 225 |
| 2d2ce5b0-4553-11e9-aa52-bf2189a03a60 | ok now switch the main language to english | english | 2.09–2.79 | 2.13–2.58 | 212 |
| f70e0d00-44ea-11e9-a1ea-79ca03012c0e | bathroom heat down | heat | 1.51–2.04 | 1.55–1.83 | 211 |
| 029c6f10-45e3-11e9-81ce-69b74fd7e64e | turn the washroom lights off | off | 1.69–2.16 | 1.77–1.95 | 208 |
| a43bc990-452c-11e9-b1e4-e5985dca719e | decrease the heating in the bedroom | bedroom | 1.50–2.10 | 1.53–1.90 | 205 |
| b93042e0-45d1-11e9-9992-dfba019cb646 | turn the lights off in the kitchen | kitchen | 1.44–2.07 | 1.49–1.88 | 195 |
| 99294ad0-44cf-11e9-a8b6-e96f2628bf65 | volume max | max | 0.94–1.44 | 0.94–1.25 | 195 |
| 4024add0-45ba-11e9-8ec0-7bf21d1cfe30 | get me the newspaper | newspaper | 0.88–1.68 | 0.91–1.49 | 191 |
