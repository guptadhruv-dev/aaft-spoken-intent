# Human vs. MFA vs. MMS_FA word-boundary agreement

8 hand-labelled recordings, 33 words (one annotator). Δ = first − second; start and end boundaries pooled. Positive signed Δ = later than the reference.

Unlabelled (empty words tier, skipped): af344d60-44e9-11e9-a1ea-79ca03012c0e, fe4eb450-4528-11e9-a843-8db76f4b5e29

## All words

| pair | words | mean abs Δ (ms) | median abs Δ | ≤20 ms | ≤50 ms | >100 ms | median signed Δ start | end |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MFA vs human | 33 | 56 | 31 | 27% | 74% | 15% | -16 | -6 |
| MMS vs human | 33 | 49 | 40 | 30% | 56% | 11% | +1 | -29 |
| MFA vs MMS | 33 | 53 | 28 | 42% | 68% | 12% | -31 | +15 |

## Target words

| pair | words | mean abs Δ (ms) | median abs Δ | ≤20 ms | ≤50 ms | >100 ms | median signed Δ start | end |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MFA vs human | 21 | 57 | 29 | 26% | 79% | 12% | -23 | +14 |
| MMS vs human | 21 | 47 | 38 | 31% | 60% | 10% | +1 | -29 |
| MFA vs MMS | 21 | 66 | 38 | 31% | 57% | 17% | -34 | +31 |

## Target spans vs. human (per slot, merged intervals)

IoU = overlap / union. Covered = share of the human span inside the aligner span. Spill / missed = aligner time outside / human time not covered.

| aligner | slot spans | mean IoU | min IoU | mean covered | mean spill (ms) | mean missed (ms) |
|---|---:|---:|---:|---:|---:|---:|
| MFA | 19 | 0.78 | 0.33 | 92% | 71 | 55 |
| MMS | 19 | 0.77 | 0.37 | 83% | 26 | 78 |

## Per word (ms; Δ vs. human)

| utt | phrase | word | slot | human | MFA Δs / Δe | MMS Δs / Δe |
|---|---|---|---|---|---|---|
| 2be08190 | turn it up | turn | action | 0.59–0.75 | -21 / +31 | -8 / +36 |
| 2be08190 | turn it up | it | – | 0.75–0.91 | +31 / -8 | +56 / -3 |
| 2be08190 | turn it up | up | action | 0.91–1.08 | -8 / +119 | +78 / +66 |
| 4b54d350 | bring the newspaper | bring | action | 0.30–0.52 | -38 / -26 | -35 / -30 |
| 4b54d350 | bring the newspaper | the | – | 0.52–0.63 | -26 / -38 | -9 / -40 |
| 4b54d350 | bring the newspaper | newspaper | object | 0.63–1.32 | -38 / -52 | +0 / -147 |
| 574bd420 | decrease the temperature in the kitchen | decrease | action | 0.25–0.65 | -23 / -34 | -13 / -53 |
| 574bd420 | decrease the temperature in the kitchen | the | – | 0.65–0.80 | -34 / -101 | -13 / -100 |
| 574bd420 | decrease the temperature in the kitchen | temperature | object | 1.02–1.39 | -321 / +29 | +1 / +72 |
| 574bd420 | decrease the temperature in the kitchen | in | – | 1.39–1.47 | +29 / +65 | +92 / +58 |
| 574bd420 | decrease the temperature in the kitchen | the | – | 1.47–1.60 | +65 / -8 | +58 / +5 |
| 574bd420 | decrease the temperature in the kitchen | kitchen | location | 1.65–2.04 | -55 / +19 | -2 / -57 |
| 58a271d0 | bedroom heat down | bedroom | location | 0.02–0.42 | +23 / +40 | +23 / +2 |
| 58a271d0 | bedroom heat down | heat | object | 0.42–0.91 | +40 / -90 | +102 / -207 |
| 58a271d0 | bedroom heat down | down | action | 0.91–1.30 | +40 / +112 | +74 / -13 |
| 5aad2140 | stop music | stop | action | 0.36–0.74 | -24 / +1 | +79 / +7 |
| 5aad2140 | stop music | music | object | 0.74–1.28 | +1 / +30 | +27 / -71 |
| 6994ecf0 | could you decrease the heating | could | – | 0.22–0.32 | -8 / +3 | -16 / +6 |
| 6994ecf0 | could you decrease the heating | you | – | 0.32–0.50 | +3 / -46 | +46 / -52 |
| 6994ecf0 | could you decrease the heating | decrease | action | 0.50–1.05 | -46 / -8 | -12 / -39 |
| 6994ecf0 | could you decrease the heating | the | – | 1.05–1.18 | -8 / -41 | -19 / -71 |
| 6994ecf0 | could you decrease the heating | heating | object | 1.18–1.61 | -41 / +14 | -10 / -72 |
| 7ce50980 | increase the heating in the kitchen | increase | action | 0.38–1.39 | -14 / -670 | +17 / -48 |
| 7ce50980 | increase the heating in the kitchen | the | – | 1.39–1.53 | -310 / -68 | -28 / -86 |
| 7ce50980 | increase the heating in the kitchen | heating | object | 1.53–1.71 | -38 / +108 | -46 / +111 |
| 7ce50980 | increase the heating in the kitchen | in | – | 1.71–1.86 | +108 / +113 | +171 / +86 |
| 7ce50980 | increase the heating in the kitchen | the | – | 1.86–2.02 | +113 / +10 | +106 / +23 |
| 7ce50980 | increase the heating in the kitchen | kitchen | location | 2.02–2.48 | +10 / +25 | +83 / -21 |
| 89c6cb60 | switch the kitchen lights on | switch | action | 0.24–0.59 | -16 / -22 | +86 / -29 |
| 89c6cb60 | switch the kitchen lights on | the | – | 0.59–0.69 | -22 / -42 | -29 / -69 |
| 89c6cb60 | switch the kitchen lights on | kitchen | location | 0.69–0.98 | -42 / -24 | -8 / -39 |
| 89c6cb60 | switch the kitchen lights on | lights | object | 0.98–1.20 | -24 / -6 | -19 / +51 |
| 89c6cb60 | switch the kitchen lights on | on | action | 1.20–1.42 | -6 / +65 | +51 / -28 |
