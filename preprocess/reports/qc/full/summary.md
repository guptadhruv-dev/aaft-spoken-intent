# Alignment QC summary — full

- recordings: **30043**
- reliable targets (aligned, words match, no audio dropout): **29962 (99.7%)**
- no QC flag at all: **28160 (93.7%)**
- MFA validate+align wall time: 630.8 s

## Flag counts

| flag | recordings | rate |
|---|---:|---:|
| word_dur_outlier | 1614 | 5.4% |
| target_phones_at_floor | 261 | 0.9% |
| align_failed | 65 | 0.2% |
| audio_dropout | 55 | 0.2% |
| short_target_word | 49 | 0.2% |
| long_trail_sil | 22 | 0.1% |
| low_speech_ratio | 13 | 0.0% |
| long_lead_sil | 2 | 0.0% |
| digital_zero_in_target | 1 | 0.0% |

## Attention-target coverage

| slot | labeled (not none) | with target | mean span (s) | mean fraction of clip |
|---|---:|---:|---:|---:|
| action | 29962 | 29962 | 0.393 | 0.179 |
| object | 28692 | 28692 | 0.460 | 0.209 |
| location | 11618 | 11618 | 0.503 | 0.206 |

## Metric distributions

| metric | p5 | p25 | median | p75 | p95 |
|---|---:|---:|---:|---:|---:|
| speech_log_likelihood | -59.041 | -54.206 | -51.328 | -48.704 | -45.078 |
| phone_duration_deviation | 1.206 | 1.555 | 1.881 | 2.264 | 3.23 |
| snr | 10.51 | 16.567 | 19.571 | 22.16 | 27.825 |
| speech_ratio | 0.364 | 0.486 | 0.569 | 0.65 | 0.76 |
| lead_sil | 0.11 | 0.29 | 0.4 | 0.52 | 0.8 |
| trail_sil | 0.189 | 0.383 | 0.507 | 0.679 | 1.066 |
| min_target_word_dur | 0.13 | 0.21 | 0.29 | 0.38 | 0.51 |
| min_target_phone_dur | 0.049 | 0.063 | 0.073 | 0.088 | 0.123 |
| internal_zero_s | 0.0 | 0.0 | 0.0 | 0.0 | 0.123 |
| max_internal_zero_s | 0.0 | 0.0 | 0.0 | 0.0 | 0.071 |

## Flagged recordings

| utt_id | phrase | flags | speech LL |
|---|---|---|---:|
| eaa54110-4511-11e9-9539-7f047cfe24d1 | switch off the lights in the bedroom | short_target_word, target_phones_at_floor, audio_dropout, word_dur_outlier | -64.037 |
| 36a7df50-4512-11e9-9539-7f047cfe24d1 | louder phone | target_phones_at_floor, low_speech_ratio, audio_dropout, word_dur_outlier | None |
| 977a3960-45ce-11e9-9992-dfba019cb646 | switch on the lights in the bedroom | short_target_word, target_phones_at_floor, word_dur_outlier | -73.413 |
| 9f35fcc0-460f-11e9-bc65-55b32b211b66 | turn the bathroom lights on | short_target_word, target_phones_at_floor, word_dur_outlier | -69.274 |
| f986edb0-4515-11e9-9035-7943ec3b842a | bring me my shoes | target_phones_at_floor, audio_dropout, word_dur_outlier | -67.979 |
| 3eb6da70-4611-11e9-bc65-55b32b211b66 | get me some juice | short_target_word, target_phones_at_floor, word_dur_outlier | -66.523 |
| 46c595b0-45d7-11e9-81ce-69b74fd7e64e | switch the lights on | short_target_word, target_phones_at_floor, word_dur_outlier | -66.244 |
| 237831f0-44e5-11e9-bb82-bdba769643e7 | go get me some juice | short_target_word, target_phones_at_floor, word_dur_outlier | -66.191 |
| 3eb24ba0-4516-11e9-9035-7943ec3b842a | ok now switch the main language to german | target_phones_at_floor, audio_dropout, word_dur_outlier | -65.537 |
| 5718b1b0-44e0-11e9-bb82-bdba769643e7 | too quiet | short_target_word, target_phones_at_floor, word_dur_outlier | -65.455 |
| 70a40510-4631-11e9-bc65-55b32b211b66 | switch the kitchen lights on | short_target_word, target_phones_at_floor, word_dur_outlier | -61.961 |
| 6a4a90b0-4507-11e9-a1ea-79ca03012c0e | switch off the lights in the bedroom | short_target_word, target_phones_at_floor, word_dur_outlier | -60.876 |
| ae93d150-45de-11e9-81ce-69b74fd7e64e | turn the lights on in the kitchen | short_target_word, target_phones_at_floor, word_dur_outlier | -58.813 |
| a2603b20-44d1-11e9-a8b6-e96f2628bf65 | turn up the heat | long_trail_sil, low_speech_ratio, word_dur_outlier | -58.591 |
| efb05f60-457e-11e9-9600-8f19ade2128c | turn the heat up in the bathroom | short_target_word, target_phones_at_floor, long_trail_sil | -56.008 |
| 5ddf1760-4507-11e9-a1ea-79ca03012c0e | switch the lights off in the kitchen | short_target_word, target_phones_at_floor, word_dur_outlier | -54.723 |
| d7f887a0-459a-11e9-bf4b-216bfa333ac2 | set my phone's language to korean | short_target_word, target_phones_at_floor, word_dur_outlier | -52.907 |
| c5429860-4510-11e9-9539-7f047cfe24d1 | switch the kitchen lights on | short_target_word, target_phones_at_floor, word_dur_outlier | -51.125 |
| 892d4520-45ea-11e9-b578-494a5b19ab8b | i need volume | long_trail_sil, low_speech_ratio, word_dur_outlier | -47.267 |
| 8d3a2770-4511-11e9-9539-7f047cfe24d1 | switch on the lights in the bedroom | short_target_word, target_phones_at_floor, audio_dropout | None |
| b2b49680-4515-11e9-9035-7943ec3b842a | decrease the heating in the bathroom | target_phones_at_floor, audio_dropout, word_dur_outlier | None |
| db915880-451b-11e9-9035-7943ec3b842a | set my phone's language to korean | target_phones_at_floor, audio_dropout, word_dur_outlier | None |
| df0f6b70-450a-11e9-9539-7f047cfe24d1 | bring me some juice | target_phones_at_floor, word_dur_outlier | -87.676 |
| 21f47670-4609-11e9-bc65-55b32b211b66 | bring shoes | target_phones_at_floor, word_dur_outlier | -84.737 |
| 682f6480-4599-11e9-bf4b-216bfa333ac2 | far too loud | target_phones_at_floor, word_dur_outlier | -83.459 |
| fcb647b0-45f1-11e9-aa19-e96346c3828f | resume | target_phones_at_floor, low_speech_ratio | -82.757 |
| a0636dd0-44de-11e9-a8b6-e96f2628bf65 | play | target_phones_at_floor, low_speech_ratio | -82.473 |
| c76a4210-450a-11e9-9539-7f047cfe24d1 | bring me the newspaper | target_phones_at_floor, word_dur_outlier | -78.641 |
| 165fd520-4609-11e9-bc65-55b32b211b66 | louder please | target_phones_at_floor, word_dur_outlier | -77.813 |
| 2f08e370-4468-11e9-beaa-1f3e1eab7bff | turn the heat up in the washroom | short_target_word, target_phones_at_floor | -77.539 |
| 2254cb50-450b-11e9-9539-7f047cfe24d1 | get me my shoes | target_phones_at_floor, word_dur_outlier | -76.435 |
| 03d29540-450b-11e9-9539-7f047cfe24d1 | bring socks | target_phones_at_floor, word_dur_outlier | -75.303 |
| b7aff240-4512-11e9-9539-7f047cfe24d1 | far too loud | target_phones_at_floor, word_dur_outlier | -74.214 |
| 89c47890-44d8-11e9-a8b6-e96f2628bf65 | volume down | target_phones_at_floor, low_speech_ratio | -74.096 |
| 612d65c0-450c-11e9-9539-7f047cfe24d1 | switch off the lamp | target_phones_at_floor, word_dur_outlier | -72.829 |
| e2dbd460-4518-11e9-9035-7943ec3b842a | turn the lights off | target_phones_at_floor, word_dur_outlier | -72.774 |
| 22f42120-4522-11e9-a843-8db76f4b5e29 | turn the lights on | target_phones_at_floor, word_dur_outlier | -72.66 |
| 448e9aa0-4599-11e9-bf4b-216bfa333ac2 | decrease volume | target_phones_at_floor, word_dur_outlier | -72.173 |
| 33089150-453a-11e9-b1e4-e5985dca719e | switch on the lights in the kitchen | target_phones_at_floor, word_dur_outlier | -71.512 |
| d7bb6d50-4547-11e9-aa52-bf2189a03a60 | too quiet | short_target_word, target_phones_at_floor | -70.507 |
| a9d08780-451b-11e9-9035-7943ec3b842a | open language settings | audio_dropout, word_dur_outlier | -69.873 |
| b7e2a160-451a-11e9-9035-7943ec3b842a | decrease the temperature | target_phones_at_floor, audio_dropout | -66.897 |
| bf0e0270-4599-11e9-bf4b-216bfa333ac2 | turn the heat up in the washroom | target_phones_at_floor, word_dur_outlier | -66.219 |
| 12d14fb0-4523-11e9-a843-8db76f4b5e29 | switch off the washroom lights | target_phones_at_floor, word_dur_outlier | -65.957 |
| 8e659f60-4522-11e9-a843-8db76f4b5e29 | kitchen lights on | target_phones_at_floor, word_dur_outlier | -65.679 |
| 1acfbaa0-4512-11e9-9539-7f047cfe24d1 | louder please | audio_dropout, word_dur_outlier | -65.648 |
| d027b880-444f-11e9-beaa-1f3e1eab7bff | turn the sound up | short_target_word, target_phones_at_floor | -65.612 |
| 4bdc4a60-4610-11e9-bc65-55b32b211b66 | that's too loud | target_phones_at_floor, word_dur_outlier | -65.232 |
| 19626380-4458-11e9-beaa-1f3e1eab7bff | decrease the temperature in the washroom | target_phones_at_floor, word_dur_outlier | -64.729 |
| f3e49d30-4510-11e9-9539-7f047cfe24d1 | set my phone's language to chinese | target_phones_at_floor, word_dur_outlier | -63.277 |
| 8bfcd330-4516-11e9-9035-7943ec3b842a | lights on | short_target_word, target_phones_at_floor | -63.235 |
| 78a016f0-45dc-11e9-81ce-69b74fd7e64e | turn up the heat in the washroom | short_target_word, target_phones_at_floor | -63.045 |
| 047881b0-4599-11e9-bf4b-216bfa333ac2 | lights off in the bedroom | short_target_word, target_phones_at_floor | -61.972 |
| cc358a40-4611-11e9-bc65-55b32b211b66 | set language to english | target_phones_at_floor, word_dur_outlier | -61.97 |
| 9a172a60-45d9-11e9-81ce-69b74fd7e64e | turn up the heat in the bathroom | target_phones_at_floor, word_dur_outlier | -61.825 |
| 0ded2890-45ee-11e9-aa19-e96346c3828f | turn up the temperature | target_phones_at_floor, word_dur_outlier | -61.659 |
| 57d05730-4507-11e9-a1ea-79ca03012c0e | turn the lights off in the kitchen | short_target_word, target_phones_at_floor | -61.491 |
| 4eb79540-455d-11e9-aa52-bf2189a03a60 | bring me my shoes | target_phones_at_floor, word_dur_outlier | -61.325 |
| d43233a0-4554-11e9-aa52-bf2189a03a60 | turn on the washroom lights | target_phones_at_floor, word_dur_outlier | -61.062 |
| 243febc0-4506-11e9-a1ea-79ca03012c0e | set my phone's language to english | target_phones_at_floor, word_dur_outlier | -61.024 |
| 70a063c0-45fe-11e9-bc65-55b32b211b66 | turn the heat up in the kitchen | short_target_word, target_phones_at_floor | -60.97 |
| d6eaca30-4473-11e9-a9a5-5dbec3b8816a | i need to practice my chinese switch the language | target_phones_at_floor, word_dur_outlier | -60.671 |
| d6952fd0-45d6-11e9-81ce-69b74fd7e64e | turn the lights on | target_phones_at_floor, word_dur_outlier | -60.57 |
| 2a0357c0-45da-11e9-81ce-69b74fd7e64e | turn the heat down in the bathroom | target_phones_at_floor, word_dur_outlier | -60.401 |
| 7789a220-4511-11e9-9539-7f047cfe24d1 | turn up the temperature in the kitchen | target_phones_at_floor, word_dur_outlier | -60.324 |
| 6a6db890-4595-11e9-9600-8f19ade2128c | far too quiet | target_phones_at_floor, word_dur_outlier | -59.746 |
| 4e3ae160-45f0-11e9-aa19-e96346c3828f | turn the heat up in the washroom | short_target_word, target_phones_at_floor | -59.736 |
| 23a12070-4516-11e9-9035-7943ec3b842a | increase the heating in the bedroom | target_phones_at_floor, word_dur_outlier | -59.598 |
| ecb70c80-4481-11e9-a9a5-5dbec3b8816a | switch on the kitchen lights | short_target_word, target_phones_at_floor | -59.582 |
| 00c1dc20-45b6-11e9-8ec0-7bf21d1cfe30 | turn the heat up in the bathroom | short_target_word, target_phones_at_floor | -59.445 |
| 4d74a2c0-4451-11e9-beaa-1f3e1eab7bff | decrease the heating in the bedroom | target_phones_at_floor, word_dur_outlier | -59.141 |
| bd2cf280-45fe-11e9-bc65-55b32b211b66 | turn the heat up in the washroom | short_target_word, target_phones_at_floor | -59.002 |
| 9b391200-4511-11e9-9539-7f047cfe24d1 | turn the heat up in the washroom | short_target_word, target_phones_at_floor | -58.876 |
| acb06930-450b-11e9-9539-7f047cfe24d1 | i need to practice my chinese switch the language | target_phones_at_floor, word_dur_outlier | -58.858 |
| 72564bf0-4610-11e9-bc65-55b32b211b66 | turn up the temperature in the kitchen | target_phones_at_floor, word_dur_outlier | -58.74 |
| 89e6b5e0-4541-11e9-b1e4-e5985dca719e | turn off the lights in the bedroom | target_phones_at_floor, word_dur_outlier | -58.611 |
| a9508e60-45a5-11e9-bf4b-216bfa333ac2 | turn down the heat in the washroom | target_phones_at_floor, word_dur_outlier | -58.19 |
| 1c11ac50-4519-11e9-9035-7943ec3b842a | put on the music | target_phones_at_floor, word_dur_outlier | -58.087 |
| 926ab860-45dc-11e9-81ce-69b74fd7e64e | turn up the heat in the bathroom | short_target_word, target_phones_at_floor | -57.923 |
| 70cedfe0-45d4-11e9-9992-dfba019cb646 | turn on the lights in the bedroom | target_phones_at_floor, word_dur_outlier | -57.913 |
| 7bf7fc10-45fe-11e9-bc65-55b32b211b66 | turn the temperature in the bedroom up | short_target_word, target_phones_at_floor | -57.856 |
| f92b45d0-45e9-11e9-b578-494a5b19ab8b | turn up the temperature in the bedroom | target_phones_at_floor, word_dur_outlier | -57.759 |
| 018d4510-454b-11e9-aa52-bf2189a03a60 | turn up the heat in the kitchen | target_phones_at_floor, word_dur_outlier | -57.593 |
| 884c5180-451a-11e9-9035-7943ec3b842a | turn the heat up in the bathroom | short_target_word, target_phones_at_floor | -57.325 |
| 2f476d40-44cf-11e9-a8b6-e96f2628bf65 | set language to chinese | target_phones_at_floor, word_dur_outlier | -57.252 |
| 222ef800-4504-11e9-a1ea-79ca03012c0e | lights on in the washroom | short_target_word, target_phones_at_floor | -57.199 |
| 9fc6ebe0-447f-11e9-a9a5-5dbec3b8816a | turn the lights off | short_target_word, target_phones_at_floor | -57.044 |
| c4b058d0-4473-11e9-a9a5-5dbec3b8816a | set my phone's language to chinese | target_phones_at_floor, word_dur_outlier | -56.979 |
| 1ee5ffd0-450a-11e9-9539-7f047cfe24d1 | turn the heat up in the bathroom | short_target_word, target_phones_at_floor | -56.912 |
| 69ecfcb0-441d-11e9-beaa-1f3e1eab7bff | turn the temperature in the bedroom down | long_trail_sil, word_dur_outlier | -56.895 |
| 38821620-45d9-11e9-81ce-69b74fd7e64e | turn the heat up in the bathroom | short_target_word, target_phones_at_floor | -56.876 |
| 35a766a0-450f-11e9-9539-7f047cfe24d1 | turn up the heat in the kitchen | target_phones_at_floor, word_dur_outlier | -56.697 |
| a5ea7d60-4610-11e9-bc65-55b32b211b66 | turn up the washroom temperature | target_phones_at_floor, word_dur_outlier | -56.678 |
| 9603d3d0-450f-11e9-9539-7f047cfe24d1 | turn the heat up in the bathroom | short_target_word, target_phones_at_floor | -56.455 |
| 31d60760-44cf-11e9-a8b6-e96f2628bf65 | set language to german | target_phones_at_floor, word_dur_outlier | -56.407 |
| a569b680-4511-11e9-9539-7f047cfe24d1 | turn the temperature up in the bathroom | short_target_word, target_phones_at_floor | -56.343 |
| f4005260-459b-11e9-bf4b-216bfa333ac2 | turn down the temperature in the bedroom | target_phones_at_floor, word_dur_outlier | -56.139 |
| 15b43560-4615-11e9-bc65-55b32b211b66 | ok now switch the main language to german | target_phones_at_floor, word_dur_outlier | -56.088 |
| 26762ee0-4515-11e9-9035-7943ec3b842a | lights on in the kitchen | target_phones_at_floor, word_dur_outlier | -55.977 |
| 58d3ad50-44ce-11e9-a8b6-e96f2628bf65 | turn the heat up in the kitchen | short_target_word, target_phones_at_floor | -55.84 |
| 3319c5c0-45f2-11e9-aa19-e96346c3828f | turn up the temperature | long_trail_sil, word_dur_outlier | -55.789 |
| 5f22deb0-441a-11e9-85a0-dd11eb2f13b6 | turn the temperature up in the washroom | target_phones_at_floor, word_dur_outlier | -55.738 |
| 67319a70-4513-11e9-9539-7f047cfe24d1 | switch off the lamp | target_phones_at_floor, word_dur_outlier | -55.536 |
| 4cefd260-4501-11e9-a1ea-79ca03012c0e | lights on in the washroom | short_target_word, target_phones_at_floor | -55.335 |
| 01406e80-4554-11e9-aa52-bf2189a03a60 | switch on the lights | long_trail_sil, low_speech_ratio | -55.089 |
| ff7283f0-4561-11e9-9600-8f19ade2128c | turn the heat up in the bathroom | short_target_word, target_phones_at_floor | -55.048 |
| b076b470-4515-11e9-9035-7943ec3b842a | turn on the lights in the bedroom | target_phones_at_floor, word_dur_outlier | -55.032 |
| c1696cd0-4413-11e9-85a0-dd11eb2f13b6 | turn the kitchen temperature up | short_target_word, target_phones_at_floor | -54.961 |
| 7a6e9120-4436-11e9-beaa-1f3e1eab7bff | turn up the temperature in the kitchen | target_phones_at_floor, word_dur_outlier | -54.869 |
| a9324e90-4411-11e9-85a0-dd11eb2f13b6 | switch on the lights in the kitchen | target_phones_at_floor, word_dur_outlier | -54.743 |
| ded6f2f0-44e1-11e9-bb82-bdba769643e7 | go get me some juice | target_phones_at_floor, word_dur_outlier | -54.003 |
| 7e0438f0-4510-11e9-9539-7f047cfe24d1 | turn the lights off | short_target_word, target_phones_at_floor | -53.988 |
| f78185f0-4503-11e9-a1ea-79ca03012c0e | switch on the lights in the kitchen | target_phones_at_floor, word_dur_outlier | -53.959 |
| 91453a50-450f-11e9-9539-7f047cfe24d1 | turn the temperature up in the bathroom | short_target_word, target_phones_at_floor | -53.57 |
| 7863caf0-4510-11e9-9539-7f047cfe24d1 | switch on the lights | short_target_word, target_phones_at_floor | -53.499 |
| 830bb7c0-450f-11e9-9539-7f047cfe24d1 | turn the temperature in the bedroom up | short_target_word, target_phones_at_floor | -53.431 |
| 11f1cbb0-4550-11e9-aa52-bf2189a03a60 | turn the temperature down in the bathroom | target_phones_at_floor, word_dur_outlier | -53.425 |
| 12103800-4633-11e9-bc65-55b32b211b66 | turn the temperature down in the bathroom | short_target_word, target_phones_at_floor | -53.29 |
| 16bb7b90-45ba-11e9-8ec0-7bf21d1cfe30 | turn the heat down in the washroom | target_phones_at_floor, word_dur_outlier | -53.081 |
| 2ed345b0-4532-11e9-b1e4-e5985dca719e | turn the temperature up in the bathroom | short_target_word, target_phones_at_floor | -53.08 |
| 6b6a7970-4524-11e9-a843-8db76f4b5e29 | turn the temperature down | target_phones_at_floor, word_dur_outlier | -53.061 |
| 042342c0-450a-11e9-9539-7f047cfe24d1 | turn the heat up in the washroom | short_target_word, target_phones_at_floor | -52.988 |
| 29e53390-4539-11e9-b1e4-e5985dca719e | decrease volume | long_trail_sil, low_speech_ratio | -52.41 |
| 2edd7480-4556-11e9-aa52-bf2189a03a60 | turn the heat up in the kitchen | target_phones_at_floor, word_dur_outlier | -52.408 |
| 913c01c0-45ef-11e9-aa19-e96346c3828f | turn the heat down in the bathroom | target_phones_at_floor, word_dur_outlier | -51.901 |
| d0c0af60-455b-11e9-aa52-bf2189a03a60 | turn the kitchen temperature down | long_trail_sil, word_dur_outlier | -51.474 |
| 6b876c70-4415-11e9-85a0-dd11eb2f13b6 | turn the temperature in the bedroom down | long_trail_sil, word_dur_outlier | -50.881 |
| 385159b0-454b-11e9-aa52-bf2189a03a60 | turn the temperature in the bedroom down | long_trail_sil, word_dur_outlier | -50.074 |
| f2be7b60-45ce-11e9-9992-dfba019cb646 | turn the volume up | short_target_word, target_phones_at_floor | -49.85 |
| fbc7efc0-44e3-11e9-bb82-bdba769643e7 | volume lower | long_lead_sil, low_speech_ratio | -48.216 |
| b5bebd60-4411-11e9-85a0-dd11eb2f13b6 | turn on the lights in the bedroom | target_phones_at_floor, word_dur_outlier | -46.175 |
| 0030e0a0-450f-11e9-9539-7f047cfe24d1 | switch off the lights | align_failed, audio_dropout | None |
| 3e50f5f0-450f-11e9-9539-7f047cfe24d1 | turn off the music | align_failed, audio_dropout | None |
| 88ca66b0-4510-11e9-9539-7f047cfe24d1 | turn on the lights | target_phones_at_floor, audio_dropout | None |
| 2fd2de60-4511-11e9-9539-7f047cfe24d1 | turn the temperature down | target_phones_at_floor, audio_dropout | None |
| 516058a0-4511-11e9-9539-7f047cfe24d1 | turn the lamp on | align_failed, audio_dropout | None |
| 6afa4d20-4511-11e9-9539-7f047cfe24d1 | switch on the kitchen lights | align_failed, audio_dropout | None |
| 80c86c90-4511-11e9-9539-7f047cfe24d1 | turn the kitchen lights on | align_failed, audio_dropout | None |
| a10af040-4511-11e9-9539-7f047cfe24d1 | turn the washroom lights on | target_phones_at_floor, audio_dropout | None |
| bc9ee000-4511-11e9-9539-7f047cfe24d1 | bathroom lights on | align_failed, audio_dropout | None |
| ce3ff790-4511-11e9-9539-7f047cfe24d1 | turn the lights off in the kitchen | align_failed, audio_dropout | None |
| db61c890-4511-11e9-9539-7f047cfe24d1 | lights off in the kitchen | align_failed, audio_dropout | None |
| 42e1e860-4512-11e9-9539-7f047cfe24d1 | far too quiet | align_failed, audio_dropout | None |
| 4c162b80-4512-11e9-9539-7f047cfe24d1 | i need to hear this increase the volume | align_failed, audio_dropout | None |
| a6651100-4512-11e9-9539-7f047cfe24d1 | decrease the volume | align_failed, audio_dropout | None |
| cb564fb0-4512-11e9-9539-7f047cfe24d1 | could you increase the heating | align_failed, audio_dropout | None |
| e218e140-4512-11e9-9539-7f047cfe24d1 | turn the kitchen temperature up | align_failed, audio_dropout | None |
| f6cc9000-4512-11e9-9539-7f047cfe24d1 | turn the heat up in the kitchen | align_failed, audio_dropout | None |
| 0687f7a0-4513-11e9-9539-7f047cfe24d1 | turn up the bedroom heat | align_failed, audio_dropout | None |
| 22966e90-4513-11e9-9539-7f047cfe24d1 | turn the heat up in the washroom | align_failed, audio_dropout | None |
| 397561c0-4513-11e9-9539-7f047cfe24d1 | turn up the heat in the bathroom | align_failed, audio_dropout | None |
| 4e0052d0-4513-11e9-9539-7f047cfe24d1 | increase the heating in the bathroom | align_failed, audio_dropout | None |
| 7daa78d0-4513-11e9-9539-7f047cfe24d1 | decrease the heating | align_failed, audio_dropout | None |
| c38fff00-4513-11e9-9539-7f047cfe24d1 | turn down the heat in the washroom | align_failed, audio_dropout | None |
| ebbae4e0-4513-11e9-9539-7f047cfe24d1 | decrease the heating in the washroom | align_failed, audio_dropout | None |
| cd2478a0-4515-11e9-9035-7943ec3b842a | bring the newspaper | align_failed, audio_dropout | None |
| e66fd7f0-4515-11e9-9035-7943ec3b842a | bring me my socks | align_failed, audio_dropout | None |
| 16862d40-4516-11e9-9035-7943ec3b842a | switch language | align_failed, audio_dropout | None |
| f8194c90-4518-11e9-9035-7943ec3b842a | turn the volume down | align_failed, audio_dropout | None |
| 319184b0-4519-11e9-9035-7943ec3b842a | switch off the lamp | align_failed, audio_dropout | None |
| 59e52840-4519-11e9-9035-7943ec3b842a | switch the bedroom lights on | align_failed, audio_dropout | None |
| 9bfabab0-4519-11e9-9035-7943ec3b842a | switch the lights off in the kitchen | align_failed, audio_dropout | None |
| dd3bbf10-4519-11e9-9035-7943ec3b842a | increase the volume | align_failed, audio_dropout | None |
| 074c54e0-451a-11e9-9035-7943ec3b842a | decrease volume | align_failed, audio_dropout | None |
| 731baa90-451a-11e9-9035-7943ec3b842a | increase the temperature in the bedroom | target_phones_at_floor, audio_dropout | None |
| 97976b20-451a-11e9-9035-7943ec3b842a | turn the temperature up in the bathroom | align_failed, audio_dropout | None |
| d25e6a60-451a-11e9-9035-7943ec3b842a | turn down the heat in the kitchen | align_failed, audio_dropout | None |
| e3deda90-451a-11e9-9035-7943ec3b842a | decrease the heating in the kitchen | align_failed, audio_dropout | None |
| f46b9bf0-451a-11e9-9035-7943ec3b842a | turn down the bedroom heat | align_failed, audio_dropout | None |
| 01a90b40-451b-11e9-9035-7943ec3b842a | decrease the temperature in the bedroom | align_failed, audio_dropout | None |
| 16a5d0f0-451b-11e9-9035-7943ec3b842a | turn the heat down in the washroom | align_failed, audio_dropout | None |
| 26655740-451b-11e9-9035-7943ec3b842a | turn down the bathroom temperature | align_failed, audio_dropout | None |
| 42975bc0-451b-11e9-9035-7943ec3b842a | bathroom heat down | target_phones_at_floor, audio_dropout | None |
| 5f378b60-451b-11e9-9035-7943ec3b842a | bring me the newspaper | align_failed, audio_dropout | None |
| e820d490-451b-11e9-9035-7943ec3b842a | i need to practice my german switch the language | align_failed, audio_dropout | None |
| 3a4b3860-4610-11e9-bc65-55b32b211b66 | quieter | word_dur_outlier | -101.778 |
| e6c2d810-4614-11e9-bc65-55b32b211b66 | change the language | target_phones_at_floor | -101.701 |
| dbba4d00-450a-11e9-9539-7f047cfe24d1 | fetch the newspaper | word_dur_outlier | -93.612 |
| 28016e50-450b-11e9-9539-7f047cfe24d1 | bring my shoes | word_dur_outlier | -89.715 |
| f4d32f20-4611-11e9-bc65-55b32b211b66 | set my phone's language to korean | word_dur_outlier | -87.633 |
| 24dd4af0-450b-11e9-9539-7f047cfe24d1 | bring shoes | word_dur_outlier | -85.534 |
| 3ea38ea0-4613-11e9-bc65-55b32b211b66 | that's too quiet | word_dur_outlier | -80.886 |
| edb342f0-4596-11e9-bf4b-216bfa333ac2 | could you decrease the heating please | word_dur_outlier | -77.707 |
| 35f607b0-4613-11e9-bc65-55b32b211b66 | louder phone | word_dur_outlier | -77.552 |
| 0c4a0aa0-4614-11e9-bc65-55b32b211b66 | make it cooler | word_dur_outlier | -76.459 |
| 5a0a37d0-459a-11e9-bf4b-216bfa333ac2 | stop | low_speech_ratio | -76.109 |
| f64b0e90-444f-11e9-beaa-1f3e1eab7bff | it's too loud turn it down | target_phones_at_floor | -75.861 |
| 9b54a5c0-4510-11e9-9539-7f047cfe24d1 | decrease the temperature | target_phones_at_floor | -75.519 |
| e6dc95b0-45d4-11e9-9992-dfba019cb646 | bedroom lights off | target_phones_at_floor | -75.509 |
| 93384460-4596-11e9-bf4b-216bfa333ac2 | turn the heat up in the washroom | target_phones_at_floor | -74.801 |
| 92293300-4612-11e9-bc65-55b32b211b66 | kitchen lights on | target_phones_at_floor | -73.823 |
| b526d000-450a-11e9-9539-7f047cfe24d1 | stop music | digital_zero_in_target | -73.124 |
| 297e0ae0-45c9-11e9-8ec0-7bf21d1cfe30 | kitchen lights on | target_phones_at_floor | -72.279 |
| 5fd74aa0-4517-11e9-9035-7943ec3b842a | play the music | target_phones_at_floor | -71.761 |
| 70e02170-4475-11e9-a9a5-5dbec3b8816a | increase the temperature | word_dur_outlier | -71.16 |
| eee86fb0-4627-11e9-bc65-55b32b211b66 | kitchen lights on | target_phones_at_floor | -70.848 |
| b35cf1c0-4594-11e9-9600-8f19ade2128c | switch off the lamp | word_dur_outlier | -70.546 |
| 51d3d980-4596-11e9-bf4b-216bfa333ac2 | more heat | target_phones_at_floor | -70.094 |
| 25e9afe0-4521-11e9-a843-8db76f4b5e29 | turn the heat down in the kitchen | word_dur_outlier | -69.394 |
| 99e3ecd0-4512-11e9-9539-7f047cfe24d1 | quieter | word_dur_outlier | -69.339 |
| 615af020-44e5-11e9-bb82-bdba769643e7 | language settings | word_dur_outlier | -69.246 |
| 052bcb60-4505-11e9-a1ea-79ca03012c0e | bedroom heat up | target_phones_at_floor | -69.171 |
| d8dc3060-4467-11e9-beaa-1f3e1eab7bff | volume lower | long_trail_sil | -69.09 |
| 45157350-4598-11e9-bf4b-216bfa333ac2 | lights on | target_phones_at_floor | -68.557 |
| c5258470-4455-11e9-beaa-1f3e1eab7bff | increase the sound | target_phones_at_floor | -67.949 |
| b0fe0020-4505-11e9-a1ea-79ca03012c0e | go get the newspaper | target_phones_at_floor | -67.925 |
| c0064460-4505-11e9-a1ea-79ca03012c0e | go get me some juice | word_dur_outlier | -67.422 |
| d82d02a0-447d-11e9-a9a5-5dbec3b8816a | bring newspaper | word_dur_outlier | -67.301 |
| f154f2c0-45ee-11e9-aa19-e96346c3828f | increase the heating | word_dur_outlier | -67.037 |
| 43199e60-450b-11e9-9539-7f047cfe24d1 | switch language | target_phones_at_floor | -66.906 |
| af3721d0-4510-11e9-9539-7f047cfe24d1 | fetch my shoes | word_dur_outlier | -66.865 |
| 5e170bc0-4511-11e9-9539-7f047cfe24d1 | switch off the lamp | target_phones_at_floor | -66.847 |
| eb1cb990-4596-11e9-bf4b-216bfa333ac2 | could you decrease the heating | word_dur_outlier | -66.752 |
| c8cea890-4450-11e9-beaa-1f3e1eab7bff | turn up the heat in the washroom | word_dur_outlier | -66.729 |
| e7674be0-4608-11e9-bc65-55b32b211b66 | decrease the temperature in the bathroom | word_dur_outlier | -66.633 |
| 5e026380-45db-11e9-81ce-69b74fd7e64e | turn the bedroom lights on | target_phones_at_floor | -66.426 |
| 5b7a6350-44ce-11e9-a8b6-e96f2628bf65 | kitchen heat up | word_dur_outlier | -66.414 |
| 61cb7ed0-45ee-11e9-aa19-e96346c3828f | turn down the washroom temperature | long_trail_sil | -66.348 |
| e6c761d0-4599-11e9-bf4b-216bfa333ac2 | decrease the heating | target_phones_at_floor | -66.205 |
| a5e75db0-44df-11e9-a8b6-e96f2628bf65 | go get me some juice | word_dur_outlier | -66.026 |
| d3d58900-4475-11e9-a9a5-5dbec3b8816a | increase the heating in the washroom | target_phones_at_floor | -65.737 |
| 25239400-4511-11e9-9539-7f047cfe24d1 | decrease the temperature in the washroom | word_dur_outlier | -65.498 |
| 40eae640-4505-11e9-a1ea-79ca03012c0e | decrease the temperature | target_phones_at_floor | -65.487 |
| 1edb5bf0-45cf-11e9-9992-dfba019cb646 | turn it down | word_dur_outlier | -65.412 |
| 8414f810-45d8-11e9-81ce-69b74fd7e64e | bring me some juice | word_dur_outlier | -65.386 |
| 95fa1830-4501-11e9-a1ea-79ca03012c0e | lights off in the washroom | target_phones_at_floor | -65.333 |
| f4a43e80-4522-11e9-a843-8db76f4b5e29 | switch off the lights in the kitchen | word_dur_outlier | -65.291 |
| c9439c90-4473-11e9-a9a5-5dbec3b8816a | set my phone's language to german | target_phones_at_floor | -65.212 |
| f28f8ff0-44cd-11e9-a8b6-e96f2628bf65 | turn off the washroom lights | word_dur_outlier | -65.158 |
| 2a5f11d0-4465-11e9-beaa-1f3e1eab7bff | turn up the temperature in the kitchen | word_dur_outlier | -65.119 |
| 40404940-4453-11e9-beaa-1f3e1eab7bff | turn down the volume | word_dur_outlier | -65.106 |
| a6f3d180-45d8-11e9-81ce-69b74fd7e64e | fetch my socks | word_dur_outlier | -64.946 |
| 487a86d0-4515-11e9-9035-7943ec3b842a | lights on in the washroom | word_dur_outlier | -64.879 |
| bdbfc1f0-4464-11e9-beaa-1f3e1eab7bff | turn volume up | word_dur_outlier | -64.831 |
| e15c2be0-455d-11e9-aa52-bf2189a03a60 | set my phone's language to german | word_dur_outlier | -64.77 |
| 4dc1d3b0-4596-11e9-bf4b-216bfa333ac2 | could you increase the heating please | target_phones_at_floor | -64.757 |
| a4e571c0-4455-11e9-beaa-1f3e1eab7bff | turn it up | word_dur_outlier | -64.738 |
| a96ff560-4475-11e9-a9a5-5dbec3b8816a | bedroom heat up | target_phones_at_floor | -64.717 |
| 3d09b380-444c-11e9-beaa-1f3e1eab7bff | turn up the temperature in the bedroom | target_phones_at_floor | -64.52 |
| 11b2d380-4477-11e9-a9a5-5dbec3b8816a | ok now switch the main language to korean | word_dur_outlier | -64.503 |
| b47c1380-447a-11e9-a9a5-5dbec3b8816a | fetch my socks | word_dur_outlier | -64.478 |
| f928f900-4482-11e9-a9a5-5dbec3b8816a | could you decrease the heating | word_dur_outlier | -64.243 |
| bb58f110-4596-11e9-bf4b-216bfa333ac2 | increase the temperature in the washroom | word_dur_outlier | -64.182 |
| 03e36220-44df-11e9-a8b6-e96f2628bf65 | stop | word_dur_outlier | -64.01 |
| b62f7fb0-4505-11e9-a1ea-79ca03012c0e | bring me some juice | target_phones_at_floor | -63.871 |
| daaf1dd0-4476-11e9-a9a5-5dbec3b8816a | change the language | word_dur_outlier | -63.854 |
| 9f765a30-4598-11e9-bf4b-216bfa333ac2 | turn the lights on in the kitchen | target_phones_at_floor | -63.801 |
| 7a774510-4475-11e9-a9a5-5dbec3b8816a | could you increase the heating please | word_dur_outlier | -63.718 |
| 8200efc0-4515-11e9-9035-7943ec3b842a | switch off the washroom lights | word_dur_outlier | -63.706 |
| eafb5970-4597-11e9-bf4b-216bfa333ac2 | set the language | word_dur_outlier | -63.683 |
| ac738b90-45ed-11e9-aa19-e96346c3828f | make it hotter | word_dur_outlier | -63.573 |
| bd110160-44d2-11e9-a8b6-e96f2628bf65 | turn the temperature down | word_dur_outlier | -63.395 |
| fd247850-447c-11e9-a9a5-5dbec3b8816a | turn up the washroom temperature | word_dur_outlier | -63.34 |
| 380845d0-4466-11e9-beaa-1f3e1eab7bff | get me some juice | word_dur_outlier | -63.221 |
| f72517e0-4470-11e9-a9a5-5dbec3b8816a | increase the temperature in the kitchen | word_dur_outlier | -63.138 |
| a47fe350-4630-11e9-bc65-55b32b211b66 | get me my socks | target_phones_at_floor | -63.116 |
| 1df420d0-447d-11e9-a9a5-5dbec3b8816a | turn up the heat in the bathroom | word_dur_outlier | -63.061 |
| 2ba2a9d0-446f-11e9-a9a5-5dbec3b8816a | change system language | word_dur_outlier | -63.012 |
| 8cb233c0-4506-11e9-a1ea-79ca03012c0e | make the music louder | word_dur_outlier | -62.956 |
| e0334680-4450-11e9-beaa-1f3e1eab7bff | turn the temperature up in the bathroom | word_dur_outlier | -62.843 |
| 3cacfb70-4476-11e9-a9a5-5dbec3b8816a | decrease the temperature in the bedroom | word_dur_outlier | -62.826 |
| 6beca730-4473-11e9-a9a5-5dbec3b8816a | switch the language | word_dur_outlier | -62.8 |
| 48504e30-45f4-11e9-aa19-e96346c3828f | decrease the temperature in the kitchen | target_phones_at_floor | -62.774 |
| 9fc1d300-4554-11e9-aa52-bf2189a03a60 | it's too loud turn it down | word_dur_outlier | -62.76 |
| a7aac250-4510-11e9-9539-7f047cfe24d1 | turn down the temperature in the kitchen | word_dur_outlier | -62.713 |
| a59980a0-4533-11e9-b1e4-e5985dca719e | increase the temperature in the bathroom | word_dur_outlier | -62.672 |
| ef16d490-4528-11e9-a843-8db76f4b5e29 | go get me some juice | word_dur_outlier | -62.593 |
| 587b6280-447e-11e9-a9a5-5dbec3b8816a | ok now switch the main language to korean | word_dur_outlier | -62.577 |
| 37a10110-447d-11e9-a9a5-5dbec3b8816a | decrease the temperature | word_dur_outlier | -62.54 |
| f5fac970-4504-11e9-a1ea-79ca03012c0e | turn the heat up in the kitchen | target_phones_at_floor | -62.423 |
| 49a8e840-4613-11e9-bc65-55b32b211b66 | i need to hear this increase the volume | word_dur_outlier | -62.374 |
| 3c19c760-45cf-11e9-9992-dfba019cb646 | could you increase the heating | word_dur_outlier | -62.328 |
| 5e6e3730-4537-11e9-b1e4-e5985dca719e | turn the sound up | word_dur_outlier | -62.319 |
| 34b72eb0-4519-11e9-9035-7943ec3b842a | go get me some juice | word_dur_outlier | -62.311 |
| bb45bcc0-45ce-11e9-9992-dfba019cb646 | lights on in the bathroom | target_phones_at_floor | -62.265 |
| ce503c70-45db-11e9-81ce-69b74fd7e64e | turn the heat up in the bathroom | target_phones_at_floor | -62.252 |
| 84fb9970-45d6-11e9-81ce-69b74fd7e64e | that's too loud | word_dur_outlier | -62.095 |
| 2d859240-447d-11e9-a9a5-5dbec3b8816a | make it cooler | word_dur_outlier | -62.09 |
| 09840ef0-4476-11e9-a9a5-5dbec3b8816a | could you decrease the heating | word_dur_outlier | -61.965 |
| 28cc9580-4466-11e9-beaa-1f3e1eab7bff | get me the newspaper | word_dur_outlier | -61.949 |
| dfd53b80-4612-11e9-bc65-55b32b211b66 | switch the lights off in the kitchen | word_dur_outlier | -61.939 |
| 27a05310-447d-11e9-a9a5-5dbec3b8816a | increase the temperature in the bathroom | word_dur_outlier | -61.859 |
| 07e72bc0-450e-11e9-9539-7f047cfe24d1 | decrease audio volume | word_dur_outlier | -61.854 |
| 09dd3e50-452d-11e9-b1e4-e5985dca719e | go get me some juice | word_dur_outlier | -61.777 |
| 74a58c30-4599-11e9-bf4b-216bfa333ac2 | increase the temperature | target_phones_at_floor | -61.748 |
| 35c8f470-4477-11e9-a9a5-5dbec3b8816a | i need to practice my korean switch the language | word_dur_outlier | -61.703 |
| d6976600-4613-11e9-bc65-55b32b211b66 | turn up the washroom temperature | word_dur_outlier | -61.695 |
| 7eb202c0-44dc-11e9-a8b6-e96f2628bf65 | get me some juice | word_dur_outlier | -61.688 |
| 9b54ea90-4465-11e9-beaa-1f3e1eab7bff | turn down the heat in the kitchen | word_dur_outlier | -61.668 |
| 9a0a9230-4513-11e9-9539-7f047cfe24d1 | get me some juice | word_dur_outlier | -61.63 |
| e180be10-4611-11e9-bc65-55b32b211b66 | ok now switch the main language to german | word_dur_outlier | -61.603 |
| 414f3740-450e-11e9-9539-7f047cfe24d1 | turn the kitchen temperature up | target_phones_at_floor | -61.594 |
| 3fb329d0-4466-11e9-beaa-1f3e1eab7bff | go get me some juice | word_dur_outlier | -61.579 |
| 5d504320-447e-11e9-a9a5-5dbec3b8816a | ok now switch the main language to english | word_dur_outlier | -61.57 |
| d67b6aa0-45f4-11e9-aa19-e96346c3828f | bring newspaper | target_phones_at_floor | -61.57 |
| 9b0b2a90-4519-11e9-9035-7943ec3b842a | switch on the washroom lights | word_dur_outlier | -61.517 |
| 4d210f00-4516-11e9-9035-7943ec3b842a | increase the heating in the bathroom | target_phones_at_floor | -61.41 |
| 276452b0-4505-11e9-a1ea-79ca03012c0e | turn up the bathroom temperature | target_phones_at_floor | -61.311 |
| e04fb0b0-4467-11e9-beaa-1f3e1eab7bff | too loud | word_dur_outlier | -61.228 |
| 9ce33870-4475-11e9-a9a5-5dbec3b8816a | turn up the temperature in the bedroom | word_dur_outlier | -61.213 |
| 724e6200-4476-11e9-a9a5-5dbec3b8816a | decrease the temperature in the bathroom | word_dur_outlier | -61.019 |
| 0fa3c960-4516-11e9-9035-7943ec3b842a | bring shoes | word_dur_outlier | -60.986 |
| 3c1d5df0-45dc-11e9-81ce-69b74fd7e64e | more heat | word_dur_outlier | -60.956 |
| 568ea270-4596-11e9-bf4b-216bfa333ac2 | turn up the temperature in the kitchen | target_phones_at_floor | -60.95 |
| 47564e30-447d-11e9-a9a5-5dbec3b8816a | could you decrease the heating | word_dur_outlier | -60.949 |
| 1f25ded0-4595-11e9-9600-8f19ade2128c | switch the lights off in the kitchen | target_phones_at_floor | -60.929 |
| d759d520-4472-11e9-a9a5-5dbec3b8816a | decrease the temperature in the bathroom | word_dur_outlier | -60.916 |
| 86fc8150-450c-11e9-9539-7f047cfe24d1 | turn off the lights in the bedroom | word_dur_outlier | -60.907 |
| d6d18880-4505-11e9-a1ea-79ca03012c0e | bring my shoes | target_phones_at_floor | -60.885 |
| b1d8d010-4613-11e9-bc65-55b32b211b66 | turn up the heat in the kitchen | word_dur_outlier | -60.866 |
| f78019c0-45dc-11e9-81ce-69b74fd7e64e | decrease the heating in the washroom | word_dur_outlier | -60.818 |
| ba0d9f00-45db-11e9-81ce-69b74fd7e64e | switch off the washroom lights | word_dur_outlier | -60.796 |
| b8e44a00-4506-11e9-a1ea-79ca03012c0e | switch on the lamp | word_dur_outlier | -60.767 |
| bf66ef00-4474-11e9-a9a5-5dbec3b8816a | switch the lights off | word_dur_outlier | -60.71 |
| c889eb70-4521-11e9-a843-8db76f4b5e29 | allow a different language | word_dur_outlier | -60.683 |
| 4ec1eaa0-444e-11e9-beaa-1f3e1eab7bff | turn the temperature down | word_dur_outlier | -60.622 |
| 2bcc0a20-4477-11e9-a9a5-5dbec3b8816a | i need to practice my chinese switch the language | word_dur_outlier | -60.546 |
| 13b743f0-4454-11e9-beaa-1f3e1eab7bff | lights on in the washroom | word_dur_outlier | -60.541 |
| 94d4b190-452e-11e9-b1e4-e5985dca719e | fetch the newspaper | word_dur_outlier | -60.511 |
| a2f2f340-4597-11e9-bf4b-216bfa333ac2 | get me some juice | word_dur_outlier | -60.503 |
| 8aae68f0-4510-11e9-9539-7f047cfe24d1 | go get me some juice | word_dur_outlier | -60.498 |
| fe26d540-450d-11e9-9539-7f047cfe24d1 | turn off the kitchen lights | target_phones_at_floor | -60.402 |
| d4a2a2b0-4596-11e9-bf4b-216bfa333ac2 | turn the heat up in the bathroom | word_dur_outlier | -60.338 |
| 24d414b0-4472-11e9-a9a5-5dbec3b8816a | increase the heating in the bedroom | word_dur_outlier | -60.336 |
| 31c987d0-451d-11e9-9035-7943ec3b842a | too quiet | target_phones_at_floor | -60.315 |
| 509214a0-45ec-11e9-aa19-e96346c3828f | switch on the lights | target_phones_at_floor | -60.314 |
| 0c4b01b0-4477-11e9-a9a5-5dbec3b8816a | ok now switch the main language to german | word_dur_outlier | -60.311 |
| a03b52f0-450b-11e9-9539-7f047cfe24d1 | set my phone's language to korean | target_phones_at_floor | -60.297 |
| ebe1fd40-4505-11e9-a1ea-79ca03012c0e | change system language | target_phones_at_floor | -60.237 |
| 2c287520-45ef-11e9-aa19-e96346c3828f | turn the heat up in the washroom | target_phones_at_floor | -60.208 |
| 892a6240-4466-11e9-beaa-1f3e1eab7bff | ok now switch the main language to chinese | word_dur_outlier | -60.19 |
| 46ad3660-4450-11e9-beaa-1f3e1eab7bff | it's too loud turn it down | word_dur_outlier | -60.185 |
| 9a145670-4474-11e9-a9a5-5dbec3b8816a | switch the bedroom lights on | word_dur_outlier | -60.173 |
| 138dc650-447d-11e9-a9a5-5dbec3b8816a | increase the heating in the washroom | word_dur_outlier | -60.168 |
| 88eec590-4476-11e9-a9a5-5dbec3b8816a | bring me the newspaper | word_dur_outlier | -60.154 |
| f45c92a0-45dc-11e9-81ce-69b74fd7e64e | decrease the temperature in the washroom | word_dur_outlier | -60.111 |
| e51ffd70-4467-11e9-beaa-1f3e1eab7bff | far too loud | word_dur_outlier | -60.109 |
| e2ac3e50-4467-11e9-beaa-1f3e1eab7bff | that's too loud | word_dur_outlier | -60.054 |
| a320ff00-4511-11e9-9539-7f047cfe24d1 | turn up the bathroom temperature | target_phones_at_floor | -59.983 |
| b1739d30-4474-11e9-a9a5-5dbec3b8816a | turn on the bathroom lights | word_dur_outlier | -59.96 |
| 6abb8310-4598-11e9-bf4b-216bfa333ac2 | turn down the temperature | word_dur_outlier | -59.943 |
| 18f7e200-4541-11e9-b1e4-e5985dca719e | turn off the music | target_phones_at_floor | -59.92 |
| 1fa55d50-45bc-11e9-8ec0-7bf21d1cfe30 | turn on the lights | target_phones_at_floor | -59.915 |
| bcc0bf20-447d-11e9-a9a5-5dbec3b8816a | decrease the temperature in the bathroom | word_dur_outlier | -59.856 |
| 2a7b9150-44a3-11e9-a9a5-5dbec3b8816a | go get me some juice | word_dur_outlier | -59.842 |
| 53352430-4507-11e9-a1ea-79ca03012c0e | switch the lights off | target_phones_at_floor | -59.776 |
| 39d70b00-4469-11e9-beaa-1f3e1eab7bff | i need to practice my korean switch the language | word_dur_outlier | -59.772 |
| 38209d70-44e2-11e9-bb82-bdba769643e7 | set language to korean | word_dur_outlier | -59.756 |
| 8a493760-4474-11e9-a9a5-5dbec3b8816a | switch the kitchen lights on | word_dur_outlier | -59.744 |
| f2308e60-447d-11e9-a9a5-5dbec3b8816a | bring socks | word_dur_outlier | -59.736 |
| ab6a46e0-4506-11e9-a1ea-79ca03012c0e | stop the music | word_dur_outlier | -59.705 |
| 61c30690-447e-11e9-a9a5-5dbec3b8816a | set my phone's language to chinese | word_dur_outlier | -59.701 |
| 4da91ec0-459a-11e9-bf4b-216bfa333ac2 | decrease the temperature in the bathroom | word_dur_outlier | -59.687 |
| 240dc950-4534-11e9-b1e4-e5985dca719e | turn the temperature down in the washroom | word_dur_outlier | -59.685 |
| db167b60-4598-11e9-bf4b-216bfa333ac2 | switch on the bathroom lights | target_phones_at_floor | -59.634 |
| 2a27d730-444f-11e9-beaa-1f3e1eab7bff | switch the lights off in the kitchen | word_dur_outlier | -59.616 |
| 6cd179f0-4518-11e9-9035-7943ec3b842a | switch on the kitchen lights | target_phones_at_floor | -59.616 |
| cc187200-4474-11e9-a9a5-5dbec3b8816a | switch the lights off in the kitchen | word_dur_outlier | -59.6 |
| 5ad1a7f0-4515-11e9-9035-7943ec3b842a | switch the lights off | word_dur_outlier | -59.582 |
| 7cff0710-4596-11e9-bf4b-216bfa333ac2 | turn up the bedroom heat | word_dur_outlier | -59.58 |
| 3ba50110-4515-11e9-9035-7943ec3b842a | lights on in the bedroom | target_phones_at_floor | -59.539 |
| 6df40b70-45dd-11e9-81ce-69b74fd7e64e | switch the language | word_dur_outlier | -59.538 |
| 9e89e160-4466-11e9-beaa-1f3e1eab7bff | set my phone's language to english | word_dur_outlier | -59.496 |
| a0c7b630-4594-11e9-9600-8f19ade2128c | start the music | word_dur_outlier | -59.471 |
| 71aaa060-4454-11e9-beaa-1f3e1eab7bff | turn up the heat in the washroom | target_phones_at_floor | -59.47 |
| e5598be0-4597-11e9-bf4b-216bfa333ac2 | change system language | word_dur_outlier | -59.457 |
| de864490-45d6-11e9-81ce-69b74fd7e64e | switch off the lights | word_dur_outlier | -59.424 |
| 79288660-4614-11e9-bc65-55b32b211b66 | turn the heat down in the bathroom | word_dur_outlier | -59.41 |
| 07f456f0-4465-11e9-beaa-1f3e1eab7bff | too loud | word_dur_outlier | -59.39 |
| 9a76c610-4556-11e9-aa52-bf2189a03a60 | turn up the bathroom temperature | long_trail_sil | -59.352 |
| 4d04b4f0-4538-11e9-b1e4-e5985dca719e | turn the temperature up in the washroom | target_phones_at_floor | -59.306 |
| 44eee290-4466-11e9-beaa-1f3e1eab7bff | bring me my socks | word_dur_outlier | -59.261 |
| 678acc10-4515-11e9-9035-7943ec3b842a | switch the lights off in the kitchen | target_phones_at_floor | -59.258 |
| 3a85f510-45dc-11e9-81ce-69b74fd7e64e | could you decrease the heating please | word_dur_outlier | -59.218 |
| 43cdf320-446f-11e9-a9a5-5dbec3b8816a | switch the lights on | word_dur_outlier | -59.212 |
| d50c2210-4516-11e9-9035-7943ec3b842a | bring the newspaper | target_phones_at_floor | -59.21 |
| d8ddbd50-4533-11e9-b1e4-e5985dca719e | decrease the temperature in the kitchen | word_dur_outlier | -59.203 |
| 66a11230-462f-11e9-bc65-55b32b211b66 | turn up the temperature in the kitchen | target_phones_at_floor | -59.143 |
| 4b06fb20-4472-11e9-a9a5-5dbec3b8816a | turn the temperature up in the bathroom | word_dur_outlier | -59.126 |
| aebaa0a0-44d5-11e9-a8b6-e96f2628bf65 | could you decrease the heating | word_dur_outlier | -59.116 |
| 884b54c0-4596-11e9-bf4b-216bfa333ac2 | increase the heating in the bedroom | target_phones_at_floor | -59.112 |
| 76a97b90-4472-11e9-a9a5-5dbec3b8816a | turn down the temperature in the kitchen | word_dur_outlier | -59.075 |
| d1ffa0d0-44d3-11e9-a8b6-e96f2628bf65 | that's too quiet | word_dur_outlier | -59.068 |
| 18c14cd0-44ed-11e9-a1ea-79ca03012c0e | i can't hear that | word_dur_outlier | -59.055 |
| ea114a40-4468-11e9-beaa-1f3e1eab7bff | go get me my shoes | word_dur_outlier | -59.054 |
| 361331a0-45dc-11e9-81ce-69b74fd7e64e | could you decrease the heating | word_dur_outlier | -59.046 |
| e3fd5c10-453b-11e9-b1e4-e5985dca719e | turn up the bathroom temperature | target_phones_at_floor | -59.043 |
| dcf711d0-4451-11e9-beaa-1f3e1eab7bff | could you increase the heating please | word_dur_outlier | -59.024 |
| 027a4ff0-4455-11e9-beaa-1f3e1eab7bff | get me my shoes | word_dur_outlier | -59.015 |
| 66d31510-4476-11e9-a9a5-5dbec3b8816a | turn the temperature down in the bathroom | word_dur_outlier | -59.014 |
| e64276c0-460f-11e9-bc65-55b32b211b66 | switch off the washroom lights | word_dur_outlier | -58.982 |
| a3877db0-447c-11e9-a9a5-5dbec3b8816a | far too loud | word_dur_outlier | -58.964 |
| 1a3919f0-4554-11e9-aa52-bf2189a03a60 | turn up the volume | word_dur_outlier | -58.962 |
| 45555960-4512-11e9-9539-7f047cfe24d1 | bring some juice | word_dur_outlier | -58.93 |
| c9a3aef0-4518-11e9-9035-7943ec3b842a | switch the lights off | word_dur_outlier | -58.908 |
| c05711c0-452c-11e9-b1e4-e5985dca719e | turn down the bathroom temperature | word_dur_outlier | -58.896 |
| 217c1300-4515-11e9-9035-7943ec3b842a | turn the lights on in the kitchen | target_phones_at_floor | -58.799 |
| 6880b280-44cd-11e9-a8b6-e96f2628bf65 | turn up the heat | word_dur_outlier | -58.75 |
| 6d528350-4474-11e9-a9a5-5dbec3b8816a | switch off the lamp | word_dur_outlier | -58.72 |
| 9bb182d0-45c0-11e9-8ec0-7bf21d1cfe30 | turn up the temperature in the kitchen | word_dur_outlier | -58.708 |
| 6d34c840-451b-11e9-9035-7943ec3b842a | go get me my socks | word_dur_outlier | -58.698 |
| 3157af50-4632-11e9-bc65-55b32b211b66 | turn up the heat in the kitchen | target_phones_at_floor | -58.684 |
| 67e29b00-444f-11e9-beaa-1f3e1eab7bff | turn off the washroom lights | word_dur_outlier | -58.681 |
| 49526490-4436-11e9-beaa-1f3e1eab7bff | this video sound is too low turn up the volume | word_dur_outlier | -58.648 |
| 2b538050-44db-11e9-a8b6-e96f2628bf65 | turn the temperature down in the bathroom | word_dur_outlier | -58.639 |
| 4bc6e5f0-4505-11e9-a1ea-79ca03012c0e | turn down the temperature in the kitchen | target_phones_at_floor | -58.629 |
| be999a50-45dc-11e9-81ce-69b74fd7e64e | turn down the heat in the kitchen | word_dur_outlier | -58.616 |
| ee552260-4450-11e9-beaa-1f3e1eab7bff | increase the temperature in the bathroom | word_dur_outlier | -58.592 |
| 3f432740-4595-11e9-9600-8f19ade2128c | lights off in the washroom | target_phones_at_floor | -58.574 |
| 76e0d7e0-4475-11e9-a9a5-5dbec3b8816a | could you increase the heating | word_dur_outlier | -58.554 |
| bef888b0-4467-11e9-beaa-1f3e1eab7bff | this video sound is too low turn up the volume | word_dur_outlier | -58.538 |
| e2140270-4516-11e9-9035-7943ec3b842a | get me some juice | target_phones_at_floor | -58.536 |
| 8dd1ab10-4596-11e9-bf4b-216bfa333ac2 | turn the temperature up in the washroom | word_dur_outlier | -58.503 |
| 27ccbe70-4476-11e9-a9a5-5dbec3b8816a | decrease the heating in the kitchen | word_dur_outlier | -58.481 |
| e4e9d040-447d-11e9-a9a5-5dbec3b8816a | bring some juice | word_dur_outlier | -58.421 |
| b1cfbea0-462f-11e9-bc65-55b32b211b66 | turn up the bathroom temperature | word_dur_outlier | -58.393 |
| 008fef30-44d0-11e9-a8b6-e96f2628bf65 | turn the kitchen temperature up | word_dur_outlier | -58.39 |
| b1b83ef0-4482-11e9-a9a5-5dbec3b8816a | turn up the temperature in the kitchen | target_phones_at_floor | -58.377 |
| 2a857360-4506-11e9-a1ea-79ca03012c0e | i need to practice my german switch the language | word_dur_outlier | -58.373 |
| 889d5f80-449d-11e9-a9a5-5dbec3b8816a | make it louder | word_dur_outlier | -58.354 |
| 10849b70-4471-11e9-a9a5-5dbec3b8816a | turn up the temperature in the bedroom | word_dur_outlier | -58.337 |
| e7574520-45ee-11e9-aa19-e96346c3828f | bring me my shoes | long_trail_sil | -58.322 |
| 00925530-4549-11e9-aa52-bf2189a03a60 | turn down the temperature in the bedroom | word_dur_outlier | -58.316 |
| ef6fd3a0-4470-11e9-a9a5-5dbec3b8816a | turn up the temperature in the kitchen | word_dur_outlier | -58.304 |
| e170a8b0-4475-11e9-a9a5-5dbec3b8816a | turn up the heat in the bathroom | word_dur_outlier | -58.304 |
| 6b817550-454f-11e9-aa52-bf2189a03a60 | turn the kitchen temperature up | word_dur_outlier | -58.269 |
| 17e38960-45d1-11e9-9992-dfba019cb646 | go get me some juice | word_dur_outlier | -58.266 |
| 7b252d90-444f-11e9-beaa-1f3e1eab7bff | lights off in the washroom | word_dur_outlier | -58.26 |
| ea4482b0-447d-11e9-a9a5-5dbec3b8816a | go get me some juice | word_dur_outlier | -58.258 |
| 211b0350-447d-11e9-a9a5-5dbec3b8816a | turn the heat up in the bathroom | word_dur_outlier | -58.23 |
| 0df51d20-4454-11e9-beaa-1f3e1eab7bff | switch on the washroom lights | word_dur_outlier | -58.223 |
| fcbc7420-45ef-11e9-aa19-e96346c3828f | ok now switch the main language to chinese | word_dur_outlier | -58.218 |
| e0eb9600-447c-11e9-a9a5-5dbec3b8816a | turn up the temperature in the bedroom | word_dur_outlier | -58.215 |
| 20c9b000-4472-11e9-a9a5-5dbec3b8816a | increase the temperature in the bedroom | word_dur_outlier | -58.206 |
| f6158510-460f-11e9-bc65-55b32b211b66 | make it louder | word_dur_outlier | -58.174 |
| 6f35b8a0-452c-11e9-b1e4-e5985dca719e | could you decrease the heating | word_dur_outlier | -58.172 |
| 2de78290-44e4-11e9-bb82-bdba769643e7 | turn the kitchen temperature up | word_dur_outlier | -58.162 |
| 9cfca7a0-4598-11e9-bf4b-216bfa333ac2 | switch on the kitchen lights | word_dur_outlier | -58.159 |
| 72b9ccb0-45e4-11e9-b578-494a5b19ab8b | switch the kitchen lights on | word_dur_outlier | -58.159 |
| 00e83990-459a-11e9-bf4b-216bfa333ac2 | turn down the heat in the kitchen | target_phones_at_floor | -58.146 |
| d18d97c0-4518-11e9-9035-7943ec3b842a | turn up the heat | word_dur_outlier | -58.142 |
| 4ee1e1d0-4466-11e9-beaa-1f3e1eab7bff | go get me my socks | word_dur_outlier | -58.128 |
| 5cb87500-45f4-11e9-aa19-e96346c3828f | decrease the temperature in the bathroom | word_dur_outlier | -58.117 |
| bea11a60-459a-11e9-bf4b-216bfa333ac2 | set my device to chinese | word_dur_outlier | -58.116 |
| 4e0f2900-4599-11e9-bf4b-216bfa333ac2 | reduce audio volume | word_dur_outlier | -58.098 |
| 83ef11a0-45b9-11e9-8ec0-7bf21d1cfe30 | turn the temperature in the bedroom up | target_phones_at_floor | -58.049 |
| c8ae9310-4474-11e9-a9a5-5dbec3b8816a | switch off the lights in the kitchen | word_dur_outlier | -58.048 |
| ba8cc4b0-4518-11e9-9035-7943ec3b842a | turn the bathroom lights on | word_dur_outlier | -58.039 |
| 16fd5950-4477-11e9-a9a5-5dbec3b8816a | ok now switch the main language to english | word_dur_outlier | -58.014 |
| 346772f0-4517-11e9-9035-7943ec3b842a | set language to korean | target_phones_at_floor | -58.012 |
| b9ed6100-4413-11e9-85a0-dd11eb2f13b6 | more heat | word_dur_outlier | -58.004 |
| 8e1016d0-459a-11e9-bf4b-216bfa333ac2 | get me my shoes | target_phones_at_floor | -57.979 |
| d6c5ee90-44eb-11e9-a1ea-79ca03012c0e | i need to practice my chinese switch the language | word_dur_outlier | -57.961 |
| 35170e50-44df-11e9-a8b6-e96f2628bf65 | turn the lights off in the kitchen | target_phones_at_floor | -57.958 |
| 758d3e60-45ec-11e9-aa19-e96346c3828f | turn down the volume | target_phones_at_floor | -57.936 |
| fdaadd90-4504-11e9-a1ea-79ca03012c0e | turn the temperature in the bedroom up | target_phones_at_floor | -57.876 |
| 804b3e80-45db-11e9-81ce-69b74fd7e64e | could you increase the heating | word_dur_outlier | -57.84 |
| 3a3bf9c0-459a-11e9-bf4b-216bfa333ac2 | decrease the heating in the washroom | word_dur_outlier | -57.83 |
| 51304920-452b-11e9-a843-8db76f4b5e29 | i need to practice my english switch the language | word_dur_outlier | -57.827 |
| f3ef19c0-44ea-11e9-a1ea-79ca03012c0e | decrease the heating in the bathroom | word_dur_outlier | -57.817 |
| 0c7882b0-4469-11e9-beaa-1f3e1eab7bff | set language to korean | word_dur_outlier | -57.817 |
| ac4c5ef0-4505-11e9-a1ea-79ca03012c0e | bring the newspaper | target_phones_at_floor | -57.805 |
| 2df90b00-4471-11e9-a9a5-5dbec3b8816a | turn the temperature in the bedroom up | word_dur_outlier | -57.805 |
| 99cd5070-4476-11e9-a9a5-5dbec3b8816a | fetch the newspaper | word_dur_outlier | -57.804 |
| 2b0b1c60-447d-11e9-a9a5-5dbec3b8816a | increase the heating in the bathroom | word_dur_outlier | -57.782 |
| a2224440-4630-11e9-bc65-55b32b211b66 | bring me my socks | target_phones_at_floor | -57.779 |
| 7c3c5580-45a5-11e9-bf4b-216bfa333ac2 | turn down the temperature in the kitchen | word_dur_outlier | -57.772 |
| e4e2e7e0-447c-11e9-a9a5-5dbec3b8816a | turn the temperature in the bedroom up | word_dur_outlier | -57.764 |
| 1148a980-4547-11e9-aa52-bf2189a03a60 | switch on the kitchen lights | word_dur_outlier | -57.685 |
| 8703eaa0-4528-11e9-a843-8db76f4b5e29 | increase the sound volume | word_dur_outlier | -57.648 |
| 1c49d120-450a-11e9-9539-7f047cfe24d1 | turn up the heat in the bathroom | target_phones_at_floor | -57.624 |
| a1c59830-45d6-11e9-81ce-69b74fd7e64e | it's too loud turn it down | word_dur_outlier | -57.621 |
| e7bfa200-447c-11e9-a9a5-5dbec3b8816a | turn up the bedroom heat | word_dur_outlier | -57.615 |
| b27b0230-4510-11e9-9539-7f047cfe24d1 | allow a different language | word_dur_outlier | -57.605 |
| acaad2e0-4466-11e9-beaa-1f3e1eab7bff | i need to practice my english switch the language | word_dur_outlier | -57.593 |
| 243d8590-4468-11e9-beaa-1f3e1eab7bff | increase the heating in the bedroom | target_phones_at_floor | -57.589 |
| 8b2b1620-45d8-11e9-81ce-69b74fd7e64e | bring some juice | word_dur_outlier | -57.589 |
| f8bd5830-447d-11e9-a9a5-5dbec3b8816a | go get me my socks | word_dur_outlier | -57.577 |
| b7eb2fa0-4598-11e9-bf4b-216bfa333ac2 | turn sound up | word_dur_outlier | -57.576 |
| d013b1f0-4468-11e9-beaa-1f3e1eab7bff | go get me some juice | word_dur_outlier | -57.554 |
| 81c0cd00-4466-11e9-beaa-1f3e1eab7bff | set language to english | word_dur_outlier | -57.549 |
| cc58b410-44dc-11e9-a8b6-e96f2628bf65 | turn up the temperature in the bedroom | word_dur_outlier | -57.549 |
| f47320d0-447c-11e9-a9a5-5dbec3b8816a | increase the temperature in the bedroom | word_dur_outlier | -57.535 |
| 2cbc50c0-452b-11e9-a843-8db76f4b5e29 | heat up | word_dur_outlier | -57.528 |
| 10a46980-4563-11e9-9600-8f19ade2128c | go get me some juice | target_phones_at_floor | -57.512 |
| 0fa08910-459a-11e9-bf4b-216bfa333ac2 | decrease the heating in the kitchen | target_phones_at_floor | -57.481 |
| a3c8c910-4453-11e9-beaa-1f3e1eab7bff | turn on the washroom lights | word_dur_outlier | -57.463 |
| dadf69c0-4630-11e9-bc65-55b32b211b66 | set my device to chinese | word_dur_outlier | -57.459 |
| 24d63890-4467-11e9-beaa-1f3e1eab7bff | switch the kitchen lights on | word_dur_outlier | -57.451 |
| 17e02d00-45dc-11e9-81ce-69b74fd7e64e | decrease sound levels | word_dur_outlier | -57.448 |
| e06b5560-446f-11e9-a9a5-5dbec3b8816a | switch the kitchen lights on | word_dur_outlier | -57.406 |
| 1e7efd70-4506-11e9-a1ea-79ca03012c0e | set my phone's language to german | target_phones_at_floor | -57.392 |
| cbb61ee0-4602-11e9-bc65-55b32b211b66 | turn the heat down | word_dur_outlier | -57.386 |
| ca7a1840-4609-11e9-bc65-55b32b211b66 | turn the temperature up in the bathroom | word_dur_outlier | -57.372 |
| c88aad60-44e2-11e9-bb82-bdba769643e7 | turn the temperature up | word_dur_outlier | -57.367 |
| 82cf4f60-452d-11e9-b1e4-e5985dca719e | switch the lights off in the kitchen | word_dur_outlier | -57.34 |
| b55325d0-457b-11e9-9600-8f19ade2128c | turn on the kitchen lights | word_dur_outlier | -57.339 |
| 0e818f10-459b-11e9-bf4b-216bfa333ac2 | turn the temperature in the bedroom up | word_dur_outlier | -57.314 |
| 9154e630-4519-11e9-9035-7943ec3b842a | increase the heating | word_dur_outlier | -57.307 |
| 4255a760-44e5-11e9-bb82-bdba769643e7 | go get me my shoes | target_phones_at_floor | -57.297 |
| 3ef4f600-447e-11e9-a9a5-5dbec3b8816a | set language to german | word_dur_outlier | -57.281 |
| 04c6cb60-452e-11e9-b1e4-e5985dca719e | make it cooler | word_dur_outlier | -57.273 |
| 8a1a0410-4503-11e9-a1ea-79ca03012c0e | pause the music | target_phones_at_floor | -57.267 |
| 9cea4630-459a-11e9-bf4b-216bfa333ac2 | use a different language | target_phones_at_floor | -57.253 |
| 38eaf920-4470-11e9-a9a5-5dbec3b8816a | turn off the lights in the bedroom | word_dur_outlier | -57.238 |
| c530b9e0-4517-11e9-9035-7943ec3b842a | turn the volume down | word_dur_outlier | -57.218 |
| 582a9430-460f-11e9-bc65-55b32b211b66 | turn on the kitchen lights | word_dur_outlier | -57.216 |
| 78422240-4549-11e9-aa52-bf2189a03a60 | turn the lights off | word_dur_outlier | -57.201 |
| dab9ae00-459b-11e9-bf4b-216bfa333ac2 | turn down the temperature in the kitchen | target_phones_at_floor | -57.201 |
| 51377200-4610-11e9-bc65-55b32b211b66 | make it quieter | word_dur_outlier | -57.194 |
| d9da14c0-44dd-11e9-a8b6-e96f2628bf65 | could you decrease the heating | word_dur_outlier | -57.187 |
| 0f5b39a0-4450-11e9-beaa-1f3e1eab7bff | increase the temperature in the kitchen | word_dur_outlier | -57.183 |
| 7bc9e7e0-44e5-11e9-bb82-bdba769643e7 | ok now switch the main language to german | word_dur_outlier | -57.18 |
| 5b682180-4597-11e9-bf4b-216bfa333ac2 | decrease the temperature in the bedroom | word_dur_outlier | -57.179 |
| 6f407190-452d-11e9-b1e4-e5985dca719e | decrease audio volume | word_dur_outlier | -57.177 |
| c68098d0-451f-11e9-a843-8db76f4b5e29 | switch the bedroom lights on | word_dur_outlier | -57.144 |
| c8ee9fc0-4468-11e9-beaa-1f3e1eab7bff | get me some juice | word_dur_outlier | -57.139 |
| dc9792a0-44d3-11e9-a8b6-e96f2628bf65 | turn the sound up | word_dur_outlier | -57.137 |
| 4711a6c0-45bf-11e9-8ec0-7bf21d1cfe30 | this video sound is too low turn up the volume | word_dur_outlier | -57.115 |
| dd8d3780-4476-11e9-a9a5-5dbec3b8816a | switch the language | word_dur_outlier | -57.092 |
| d9d96060-44fc-11e9-a1ea-79ca03012c0e | decrease sound levels | word_dur_outlier | -57.078 |
| 7fb40d00-452a-11e9-a843-8db76f4b5e29 | turn off the lights in the bedroom | word_dur_outlier | -57.077 |
| 98d2b370-44dc-11e9-a8b6-e96f2628bf65 | increase the temperature in the kitchen | word_dur_outlier | -57.075 |
| 8e3f4920-4516-11e9-9035-7943ec3b842a | turn down the washroom temperature | word_dur_outlier | -57.073 |
| 62396480-447d-11e9-a9a5-5dbec3b8816a | turn down the heat in the kitchen | word_dur_outlier | -57.064 |
| 544b1da0-45ef-11e9-aa19-e96346c3828f | louder | low_speech_ratio | -57.054 |
| b7e91390-4526-11e9-a843-8db76f4b5e29 | switch off the washroom lights | word_dur_outlier | -57.039 |
| 270cce90-44de-11e9-a8b6-e96f2628bf65 | decrease the temperature in the kitchen | word_dur_outlier | -57.029 |
| 0b5fbe80-444f-11e9-beaa-1f3e1eab7bff | switch the lights off | word_dur_outlier | -57.026 |
| dcf7b890-4516-11e9-9035-7943ec3b842a | fetch the newspaper | word_dur_outlier | -57.015 |
| ba8afff0-4468-11e9-beaa-1f3e1eab7bff | get me the newspaper | word_dur_outlier | -57.01 |
| 3c24e4f0-4611-11e9-bc65-55b32b211b66 | turn down the bathroom temperature | word_dur_outlier | -56.996 |
| cdae4960-45d6-11e9-81ce-69b74fd7e64e | pause the music | word_dur_outlier | -56.994 |
| c570b7a0-44ec-11e9-a1ea-79ca03012c0e | switch the lights off in the kitchen | word_dur_outlier | -56.989 |
| 2bc24e80-4469-11e9-beaa-1f3e1eab7bff | set my phone's language to korean | word_dur_outlier | -56.988 |
| 9ba89360-4466-11e9-beaa-1f3e1eab7bff | set my phone's language to korean | word_dur_outlier | -56.983 |
| 9547d710-4470-11e9-a9a5-5dbec3b8816a | i couldn't hear anything turn up the volume | word_dur_outlier | -56.937 |
| b2aa40e0-4452-11e9-beaa-1f3e1eab7bff | get me my socks | word_dur_outlier | -56.924 |
| 56bad970-4510-11e9-9539-7f047cfe24d1 | decrease the heating in the bathroom | word_dur_outlier | -56.887 |
| d47c7be0-457c-11e9-9600-8f19ade2128c | turn the heat up in the bathroom | target_phones_at_floor | -56.885 |
| ef9dae80-447d-11e9-a9a5-5dbec3b8816a | get me my socks | word_dur_outlier | -56.877 |
| cc4a6720-4527-11e9-a843-8db76f4b5e29 | could you decrease the heating please | word_dur_outlier | -56.874 |
| 5dcbf790-4596-11e9-bf4b-216bfa333ac2 | increase the temperature in the kitchen | target_phones_at_floor | -56.857 |
| 564d72e0-4466-11e9-beaa-1f3e1eab7bff | get me my shoes | word_dur_outlier | -56.821 |
| a711d220-451a-11e9-9035-7943ec3b842a | decrease the heating | word_dur_outlier | -56.821 |
| 08347b70-459d-11e9-bf4b-216bfa333ac2 | get me my socks | word_dur_outlier | -56.811 |
| 3ae074a0-447d-11e9-a9a5-5dbec3b8816a | decrease the heating | word_dur_outlier | -56.808 |
| a4d922f0-4598-11e9-bf4b-216bfa333ac2 | lights on in the kitchen | target_phones_at_floor | -56.807 |
| 7eb37280-4451-11e9-beaa-1f3e1eab7bff | decrease the heating in the washroom | word_dur_outlier | -56.8 |
| b93a1f30-45d7-11e9-81ce-69b74fd7e64e | could you decrease the heating please | word_dur_outlier | -56.798 |
| efe29230-44ea-11e9-a1ea-79ca03012c0e | decrease the temperature in the bathroom | word_dur_outlier | -56.783 |
| 84f16900-4612-11e9-bc65-55b32b211b66 | switch on the kitchen lights | word_dur_outlier | -56.777 |
| d50da6c0-4468-11e9-beaa-1f3e1eab7bff | get me my socks | word_dur_outlier | -56.746 |
| 8ad5db70-447e-11e9-a9a5-5dbec3b8816a | i need to practice my english switch the language | word_dur_outlier | -56.739 |
| 99b72c30-447d-11e9-a9a5-5dbec3b8816a | turn down the heat in the washroom | word_dur_outlier | -56.724 |
| 31e84660-444c-11e9-beaa-1f3e1eab7bff | increase the temperature in the kitchen | word_dur_outlier | -56.721 |
| b636c870-4612-11e9-bc65-55b32b211b66 | switch on the washroom lights | word_dur_outlier | -56.711 |
| 34eb9eb0-4475-11e9-a9a5-5dbec3b8816a | i couldn't hear anything turn up the volume | word_dur_outlier | -56.697 |
| 3d6563d0-4517-11e9-9035-7943ec3b842a | ok now switch the main language to chinese | word_dur_outlier | -56.694 |
| 5f1cd640-4501-11e9-a1ea-79ca03012c0e | switch the lights off | target_phones_at_floor | -56.693 |
| 0cea18d0-45e0-11e9-81ce-69b74fd7e64e | bring me some juice | word_dur_outlier | -56.665 |
| 22c7a9d0-44e9-11e9-a1ea-79ca03012c0e | switch the lights off in the kitchen | word_dur_outlier | -56.658 |
| 1d069cd0-44db-11e9-a8b6-e96f2628bf65 | i can't hear that | word_dur_outlier | -56.657 |
| 97356d30-4597-11e9-bf4b-216bfa333ac2 | bring the newspaper | target_phones_at_floor | -56.65 |
| 9ebb6380-4528-11e9-a843-8db76f4b5e29 | far too quiet | word_dur_outlier | -56.649 |
| cdd73430-44d0-11e9-a8b6-e96f2628bf65 | turn down the bathroom temperature | word_dur_outlier | -56.647 |
| 76c5f010-4529-11e9-a843-8db76f4b5e29 | i need to practice my korean switch the language | word_dur_outlier | -56.64 |
| ac4fca80-447a-11e9-a9a5-5dbec3b8816a | bring socks | word_dur_outlier | -56.639 |
| 9d791a20-4515-11e9-9035-7943ec3b842a | increase the sound volume | word_dur_outlier | -56.629 |
| a2b0a7c0-4613-11e9-bc65-55b32b211b66 | turn up the temperature in the kitchen | target_phones_at_floor | -56.596 |
| dfb67a50-44dd-11e9-a8b6-e96f2628bf65 | could you decrease the heating please | word_dur_outlier | -56.595 |
| b7fd00d0-4512-11e9-9539-7f047cfe24d1 | set language to chinese | word_dur_outlier | -56.587 |
| 1e412360-4501-11e9-a1ea-79ca03012c0e | switch on the kitchen lights | word_dur_outlier | -56.584 |
| ccbcc6d0-45bd-11e9-8ec0-7bf21d1cfe30 | switch off the washroom lights | word_dur_outlier | -56.559 |
| 7c01b230-4510-11e9-9539-7f047cfe24d1 | fetch the newspaper | word_dur_outlier | -56.556 |
| a2f7a840-4515-11e9-9035-7943ec3b842a | turn the lights on in the kitchen | word_dur_outlier | -56.553 |
| 442f0a00-44df-11e9-a8b6-e96f2628bf65 | kitchen lights off | target_phones_at_floor | -56.535 |
| 06ba8d70-4520-11e9-a843-8db76f4b5e29 | switch the bedroom lights off | word_dur_outlier | -56.533 |
| 308df940-441a-11e9-85a0-dd11eb2f13b6 | more heat | word_dur_outlier | -56.531 |
| a752c110-447d-11e9-a9a5-5dbec3b8816a | decrease the heating in the washroom | word_dur_outlier | -56.526 |
| 24d0bad0-459a-11e9-bf4b-216bfa333ac2 | decrease the temperature in the bedroom | word_dur_outlier | -56.522 |
| 30e19e00-450b-11e9-9539-7f047cfe24d1 | allow a different language | word_dur_outlier | -56.504 |
| df5868e0-44ea-11e9-a1ea-79ca03012c0e | turn down the bathroom temperature | word_dur_outlier | -56.502 |
| fe296920-4514-11e9-9035-7943ec3b842a | decrease the volume | word_dur_outlier | -56.472 |
| 7ec31690-44d8-11e9-a8b6-e96f2628bf65 | switch off the lights | word_dur_outlier | -56.464 |
| 1358e810-4598-11e9-bf4b-216bfa333ac2 | set my phone's language to german | word_dur_outlier | -56.441 |
| 6cba6a50-452a-11e9-a843-8db76f4b5e29 | turn the lights off in the kitchen | word_dur_outlier | -56.438 |
| 8e52c100-44dd-11e9-a8b6-e96f2628bf65 | turn up the heat in the bathroom | word_dur_outlier | -56.435 |
| 41ec06a0-4415-11e9-85a0-dd11eb2f13b6 | less heat | word_dur_outlier | -56.415 |
| 705ed8e0-4538-11e9-b1e4-e5985dca719e | increase the temperature in the bathroom | target_phones_at_floor | -56.413 |
| d49e53e0-444c-11e9-beaa-1f3e1eab7bff | decrease the temperature in the bathroom | word_dur_outlier | -56.396 |
| 31087b70-4451-11e9-beaa-1f3e1eab7bff | decrease the temperature in the kitchen | word_dur_outlier | -56.384 |
| 26406c60-4466-11e9-beaa-1f3e1eab7bff | bring me the newspaper | word_dur_outlier | -56.364 |
| 32e86f00-4612-11e9-bc65-55b32b211b66 | turn up the volume | word_dur_outlier | -56.36 |
| e0a6fa50-45d9-11e9-81ce-69b74fd7e64e | kitchen heat down | word_dur_outlier | -56.359 |
| faee67c0-4527-11e9-a843-8db76f4b5e29 | turn up the heat in the washroom | target_phones_at_floor | -56.352 |
| b8e113f0-447d-11e9-a9a5-5dbec3b8816a | turn the heat down in the bathroom | word_dur_outlier | -56.335 |
| 19834f30-44eb-11e9-a1ea-79ca03012c0e | fetch the newspaper | word_dur_outlier | -56.329 |
| 8c331fe0-44de-11e9-a8b6-e96f2628bf65 | turn the heat down in the washroom | word_dur_outlier | -56.315 |
| f94f2bf0-4501-11e9-a1ea-79ca03012c0e | too loud | target_phones_at_floor | -56.298 |
| 856a4960-44dc-11e9-a8b6-e96f2628bf65 | turn up the temperature in the kitchen | word_dur_outlier | -56.29 |
| 1d6c3000-45d9-11e9-81ce-69b74fd7e64e | set my phone's language to korean | word_dur_outlier | -56.279 |
| b01c3500-44ec-11e9-a1ea-79ca03012c0e | switch on the bathroom lights | word_dur_outlier | -56.272 |
| a4c5d120-45dc-11e9-81ce-69b74fd7e64e | less heat | word_dur_outlier | -56.272 |
| 0f7cc200-4469-11e9-beaa-1f3e1eab7bff | set language to english | word_dur_outlier | -56.252 |
| 63252a60-4549-11e9-aa52-bf2189a03a60 | stop | word_dur_outlier | -56.239 |
| d4c5e700-4476-11e9-a9a5-5dbec3b8816a | allow a different language | word_dur_outlier | -56.228 |
| a0710500-4473-11e9-a9a5-5dbec3b8816a | ok now switch the main language to chinese | word_dur_outlier | -56.223 |
| 83170930-449d-11e9-a9a5-5dbec3b8816a | turn sound up | word_dur_outlier | -56.215 |
| 28ab2370-4469-11e9-beaa-1f3e1eab7bff | set my phone's language to german | word_dur_outlier | -56.203 |
| 48801a30-4517-11e9-9035-7943ec3b842a | ok now switch the main language to english | word_dur_outlier | -56.203 |
| df688060-44e8-11e9-a1ea-79ca03012c0e | switch the bedroom lights on | word_dur_outlier | -56.19 |
| 9d444ec0-4476-11e9-a9a5-5dbec3b8816a | bring me some juice | word_dur_outlier | -56.186 |
| 6f00e740-44cf-11e9-a8b6-e96f2628bf65 | turn the lights off | word_dur_outlier | -56.161 |
| e10ab8d0-4613-11e9-bc65-55b32b211b66 | turn up the heat in the washroom | word_dur_outlier | -56.156 |
| 17824080-4516-11e9-9035-7943ec3b842a | turn up the bedroom heat | target_phones_at_floor | -56.149 |
| 8bba2ae0-44d4-11e9-a8b6-e96f2628bf65 | it's too loud turn it down | word_dur_outlier | -56.147 |
| 27f16050-45dd-11e9-81ce-69b74fd7e64e | get me the newspaper | word_dur_outlier | -56.14 |
| d4b8b8a0-451b-11e9-9035-7943ec3b842a | set language to chinese | word_dur_outlier | -56.139 |
| e09d8d20-4468-11e9-beaa-1f3e1eab7bff | bring me my shoes | word_dur_outlier | -56.129 |
| 5d405c10-4467-11e9-beaa-1f3e1eab7bff | switch off the lights in the kitchen | long_trail_sil | -56.124 |
| b49b1ba0-45d7-11e9-81ce-69b74fd7e64e | could you decrease the heating | word_dur_outlier | -56.122 |
| f190f6e0-45d9-11e9-81ce-69b74fd7e64e | turn down the bedroom heat | word_dur_outlier | -56.118 |
| 1e489650-4465-11e9-beaa-1f3e1eab7bff | could you increase the heating please | word_dur_outlier | -56.101 |
| 29286890-444f-11e9-beaa-1f3e1eab7bff | turn off the lights in the bedroom | word_dur_outlier | -56.091 |
| c96c7fb0-44d3-11e9-a8b6-e96f2628bf65 | too quiet | word_dur_outlier | -56.085 |
| 9e2fe0a0-450d-11e9-9539-7f047cfe24d1 | i couldn't hear anything turn up the volume | word_dur_outlier | -56.064 |
| c3e55380-452a-11e9-a843-8db76f4b5e29 | louder phone | word_dur_outlier | -56.04 |
| 989bd400-45e4-11e9-b578-494a5b19ab8b | switch off the lights | word_dur_outlier | -56.025 |
| b139d5f0-45dc-11e9-81ce-69b74fd7e64e | could you decrease the heating | word_dur_outlier | -56.006 |
| 7211e1b0-44d8-11e9-a8b6-e96f2628bf65 | switch on the lights | word_dur_outlier | -55.99 |
| 8e5b3140-4434-11e9-beaa-1f3e1eab7bff | turn up the heat in the washroom | target_phones_at_floor | -55.987 |
| 07793ee0-4436-11e9-beaa-1f3e1eab7bff | switch the lights off in the kitchen | word_dur_outlier | -55.968 |
| 98c4d460-4466-11e9-beaa-1f3e1eab7bff | set my phone's language to german | word_dur_outlier | -55.958 |
| 57b52d50-4473-11e9-a9a5-5dbec3b8816a | go get me my shoes | word_dur_outlier | -55.955 |
| f6e26e50-44d8-11e9-a8b6-e96f2628bf65 | turn the heat down | word_dur_outlier | -55.952 |
| 35467830-44de-11e9-a8b6-e96f2628bf65 | turn down the temperature in the bedroom | word_dur_outlier | -55.95 |
| cd1e27f0-44d1-11e9-a8b6-e96f2628bf65 | turn the heat down | word_dur_outlier | -55.946 |
| fc371000-4509-11e9-9539-7f047cfe24d1 | turn up the washroom temperature | target_phones_at_floor | -55.935 |
| 1af9b520-45f4-11e9-aa19-e96346c3828f | turn down the temperature in the bedroom | word_dur_outlier | -55.923 |
| d5f11d10-45d5-11e9-9992-dfba019cb646 | turn it down | word_dur_outlier | -55.917 |
| ef9cccd0-457d-11e9-9600-8f19ade2128c | switch on the lamp | target_phones_at_floor | -55.915 |
| b7ee8840-451a-11e9-9035-7943ec3b842a | turn down the heat in the kitchen | word_dur_outlier | -55.914 |
| 49095ff0-447e-11e9-a9a5-5dbec3b8816a | set my device to chinese | word_dur_outlier | -55.913 |
| 734a8730-4474-11e9-a9a5-5dbec3b8816a | switch the lights on | word_dur_outlier | -55.906 |
| 36835890-45dc-11e9-81ce-69b74fd7e64e | could you increase the heating please | word_dur_outlier | -55.894 |
| a3aef700-45e9-11e9-b578-494a5b19ab8b | this video sound is too low turn up the volume | word_dur_outlier | -55.889 |
| 9e9059f0-447a-11e9-a9a5-5dbec3b8816a | bring some juice | word_dur_outlier | -55.878 |
| 463863f0-45a2-11e9-bf4b-216bfa333ac2 | ok now switch the main language to english | word_dur_outlier | -55.855 |
| dbeb7de0-4504-11e9-a1ea-79ca03012c0e | could you increase the heating | word_dur_outlier | -55.841 |
| 4d9567b0-45f2-11e9-aa19-e96346c3828f | play | low_speech_ratio | -55.828 |
| d9620310-45e4-11e9-b578-494a5b19ab8b | switch the lights off in the kitchen | word_dur_outlier | -55.813 |
| f9f849c0-44ec-11e9-a1ea-79ca03012c0e | turn sound up | word_dur_outlier | -55.811 |
| 0dcb9de0-44dd-11e9-a8b6-e96f2628bf65 | increase the temperature in the bedroom | word_dur_outlier | -55.811 |
| 6a1cd6f0-4478-11e9-a9a5-5dbec3b8816a | turn up the temperature | word_dur_outlier | -55.803 |
| 8cb307d0-44ea-11e9-a1ea-79ca03012c0e | turn down the temperature in the bedroom | word_dur_outlier | -55.794 |
| 103380b0-44de-11e9-a8b6-e96f2628bf65 | turn down the heat in the kitchen | word_dur_outlier | -55.792 |
| 180dd2c0-44d6-11e9-a8b6-e96f2628bf65 | decrease the temperature in the bedroom | word_dur_outlier | -55.779 |
| 83592110-4436-11e9-beaa-1f3e1eab7bff | turn up the heat in the kitchen | target_phones_at_floor | -55.77 |
| 143037d0-45f1-11e9-aa19-e96346c3828f | that's too quiet | word_dur_outlier | -55.759 |
| 58a84800-4504-11e9-a1ea-79ca03012c0e | switch off the washroom lights | word_dur_outlier | -55.754 |
| 67924410-45ef-11e9-aa19-e96346c3828f | turn down the temperature in the bedroom | word_dur_outlier | -55.75 |
| 8e21d420-4468-11e9-beaa-1f3e1eab7bff | turn the heat down in the washroom | word_dur_outlier | -55.743 |
| e05bac60-45cc-11e9-9992-dfba019cb646 | turn the lights on in the kitchen | word_dur_outlier | -55.742 |
| 55c6c920-4597-11e9-bf4b-216bfa333ac2 | turn the bedroom heat down | word_dur_outlier | -55.731 |
| 46a9ac80-4517-11e9-9035-7943ec3b842a | turn the temperature up | word_dur_outlier | -55.731 |
| 3e399bf0-4594-11e9-9600-8f19ade2128c | turn on the lights | word_dur_outlier | -55.714 |
| 8e563e90-45fd-11e9-bc65-55b32b211b66 | turn on the lights in the bedroom | target_phones_at_floor | -55.701 |
| d4441880-4555-11e9-aa52-bf2189a03a60 | decrease sound levels | word_dur_outlier | -55.701 |
| e773ca50-44dc-11e9-a8b6-e96f2628bf65 | turn up the bedroom heat | word_dur_outlier | -55.692 |
| 55db7d50-450d-11e9-9539-7f047cfe24d1 | increase the sound | word_dur_outlier | -55.683 |
| 07892be0-44cf-11e9-a8b6-e96f2628bf65 | turn the lights on in the kitchen | word_dur_outlier | -55.678 |
| b7b61c50-44dc-11e9-a8b6-e96f2628bf65 | turn the heat up in the kitchen | word_dur_outlier | -55.677 |
| c6bb6160-45ef-11e9-aa19-e96346c3828f | go get me my socks | word_dur_outlier | -55.675 |
| 92c55670-4466-11e9-beaa-1f3e1eab7bff | ok now switch the main language to english | word_dur_outlier | -55.672 |
| f41af6d0-450d-11e9-9539-7f047cfe24d1 | turn the lights off | target_phones_at_floor | -55.653 |
| 97c434b0-4610-11e9-bc65-55b32b211b66 | turn the bedroom heat up | word_dur_outlier | -55.65 |
| 84b00e60-450e-11e9-9539-7f047cfe24d1 | increase the temperature in the kitchen | word_dur_outlier | -55.649 |
| 66ab14e0-44dd-11e9-a8b6-e96f2628bf65 | increase the temperature in the washroom | word_dur_outlier | -55.646 |
| fe5be6a0-451b-11e9-9035-7943ec3b842a | set my phone's language to english | word_dur_outlier | -55.637 |
| 2c8caca0-45d8-11e9-81ce-69b74fd7e64e | decrease the heating in the washroom | word_dur_outlier | -55.627 |
| 517f4ff0-44dd-11e9-a8b6-e96f2628bf65 | turn the heat up in the washroom | word_dur_outlier | -55.615 |
| 6704d830-44de-11e9-a8b6-e96f2628bf65 | decrease the heating in the bedroom | word_dur_outlier | -55.605 |
| d62bc700-45d3-11e9-9992-dfba019cb646 | turn up the heat | word_dur_outlier | -55.576 |
| c029dac0-447d-11e9-a9a5-5dbec3b8816a | decrease the heating in the bathroom | word_dur_outlier | -55.55 |
| 8373e6b0-44d3-11e9-a8b6-e96f2628bf65 | make it louder | word_dur_outlier | -55.55 |
| dec8c380-4520-11e9-a843-8db76f4b5e29 | turn the temperature up in the washroom | word_dur_outlier | -55.547 |
| 163b6210-44e9-11e9-a1ea-79ca03012c0e | switch the lights off | word_dur_outlier | -55.543 |
| 8018a020-45b7-11e9-8ec0-7bf21d1cfe30 | switch on the lights in the kitchen | word_dur_outlier | -55.531 |
| 91f06a40-4516-11e9-9035-7943ec3b842a | turn the temperature down in the washroom | word_dur_outlier | -55.52 |
| 09b962b0-4469-11e9-beaa-1f3e1eab7bff | set language to german | word_dur_outlier | -55.513 |
| 51e771d0-45f4-11e9-aa19-e96346c3828f | turn the temperature down in the bathroom | word_dur_outlier | -55.51 |
| 529c2210-4513-11e9-9539-7f047cfe24d1 | play the music | word_dur_outlier | -55.503 |
| 834dc9a0-44ea-11e9-a1ea-79ca03012c0e | decrease the temperature in the kitchen | word_dur_outlier | -55.468 |
| 395e7520-4615-11e9-bc65-55b32b211b66 | i need to practice my german switch the language | word_dur_outlier | -55.468 |
| ac4abc20-4614-11e9-bc65-55b32b211b66 | bring me some juice | word_dur_outlier | -55.464 |
| 5a14bda0-4472-11e9-a9a5-5dbec3b8816a | increase the temperature in the bathroom | word_dur_outlier | -55.456 |
| 31b001c0-45e0-11e9-81ce-69b74fd7e64e | go get me my socks | word_dur_outlier | -55.438 |
| 5bdc1c40-44d7-11e9-a8b6-e96f2628bf65 | switch language | word_dur_outlier | -55.431 |
| dbde7e70-4468-11e9-beaa-1f3e1eab7bff | go get me my socks | word_dur_outlier | -55.411 |
| 4516df40-455e-11e9-aa52-bf2189a03a60 | go get me my shoes | word_dur_outlier | -55.408 |
| 23c5c2b0-4456-11e9-beaa-1f3e1eab7bff | decrease the volume | word_dur_outlier | -55.406 |
| a5d23310-4613-11e9-bc65-55b32b211b66 | turn the kitchen temperature up | target_phones_at_floor | -55.394 |
| b0ffa410-44d4-11e9-a8b6-e96f2628bf65 | could you increase the heating please | word_dur_outlier | -55.378 |
| 5d739680-4466-11e9-beaa-1f3e1eab7bff | go get me my shoes | word_dur_outlier | -55.375 |
| 97a1a7c0-447f-11e9-a9a5-5dbec3b8816a | turn the lights on | target_phones_at_floor | -55.368 |
| 87097df0-45ee-11e9-aa19-e96346c3828f | turn down the bathroom temperature | word_dur_outlier | -55.361 |
| 0d642a00-4610-11e9-bc65-55b32b211b66 | i can't hear that | word_dur_outlier | -55.36 |
| 50edb250-4561-11e9-9600-8f19ade2128c | could you increase the heating please | word_dur_outlier | -55.351 |
| edddb2f0-4515-11e9-9035-7943ec3b842a | bring me some juice | word_dur_outlier | -55.344 |
| bfecca20-451f-11e9-a843-8db76f4b5e29 | turn the bedroom lights on | word_dur_outlier | -55.339 |
| dfd5f740-45f0-11e9-aa19-e96346c3828f | lights off in the bedroom | word_dur_outlier | -55.338 |
| 262fde70-4512-11e9-9539-7f047cfe24d1 | bring the newspaper | word_dur_outlier | -55.327 |
| d236ca80-44e0-11e9-bb82-bdba769643e7 | increase the heating in the kitchen | word_dur_outlier | -55.326 |
| 22a99ce0-451d-11e9-9035-7943ec3b842a | increase the sound volume | word_dur_outlier | -55.318 |
| 6802efc0-45b9-11e9-8ec0-7bf21d1cfe30 | turn up the temperature in the kitchen | target_phones_at_floor | -55.307 |
| 962d8ea0-44dd-11e9-a8b6-e96f2628bf65 | turn the heat up in the bathroom | word_dur_outlier | -55.303 |
| 2ad33cf0-4450-11e9-beaa-1f3e1eab7bff | decrease the volume | word_dur_outlier | -55.301 |
| 0834b0d0-4611-11e9-bc65-55b32b211b66 | turn down the temperature in the bedroom | word_dur_outlier | -55.297 |
| be94b360-454f-11e9-aa52-bf2189a03a60 | could you decrease the heating | word_dur_outlier | -55.28 |
| 33a7b540-45ef-11e9-aa19-e96346c3828f | increase the heating in the washroom | word_dur_outlier | -55.276 |
| 9d86e320-44d0-11e9-a8b6-e96f2628bf65 | decrease the temperature in the kitchen | word_dur_outlier | -55.27 |
| d8362160-44e0-11e9-bb82-bdba769643e7 | ok now switch the main language to chinese | word_dur_outlier | -55.261 |
| fba2d350-45da-11e9-81ce-69b74fd7e64e | increase the sound | word_dur_outlier | -55.26 |
| eabf5af0-4520-11e9-a843-8db76f4b5e29 | turn the heat up in the washroom | word_dur_outlier | -55.253 |
| 120de470-447a-11e9-a9a5-5dbec3b8816a | could you decrease the heating | word_dur_outlier | -55.232 |
| 9dc050a0-4436-11e9-beaa-1f3e1eab7bff | turn up the washroom temperature | target_phones_at_floor | -55.23 |
| 06bbda20-4469-11e9-beaa-1f3e1eab7bff | set language to chinese | word_dur_outlier | -55.191 |
| 7a0e4270-4517-11e9-9035-7943ec3b842a | set my phone's language to english | target_phones_at_floor | -55.19 |
| e2fe1260-4468-11e9-beaa-1f3e1eab7bff | get me my shoes | word_dur_outlier | -55.173 |
| 25941f70-4469-11e9-beaa-1f3e1eab7bff | set my phone's language to chinese | word_dur_outlier | -55.172 |
| 37824450-4513-11e9-9539-7f047cfe24d1 | turn the heat up | word_dur_outlier | -55.169 |
| 857cae00-44de-11e9-a8b6-e96f2628bf65 | turn down the temperature | word_dur_outlier | -55.164 |
| 198d25e0-457d-11e9-9600-8f19ade2128c | turn down the bathroom temperature | word_dur_outlier | -55.15 |
| 3b4c9c40-45e3-11e9-81ce-69b74fd7e64e | turn up the heat | word_dur_outlier | -55.148 |
| 99d5a6e0-4510-11e9-9539-7f047cfe24d1 | decrease the heating | word_dur_outlier | -55.144 |
| 9036b3b0-4513-11e9-9539-7f047cfe24d1 | switch on the lights in the bedroom | word_dur_outlier | -55.139 |
| e5d4feb0-44ed-11e9-a1ea-79ca03012c0e | turn the heat up in the bathroom | word_dur_outlier | -55.134 |
| 0afa7de0-451c-11e9-9035-7943ec3b842a | i need to practice my english switch the language | word_dur_outlier | -55.121 |
| 96b633d0-45d3-11e9-9992-dfba019cb646 | turn the lights on | word_dur_outlier | -55.117 |
| f2ac0b30-45d6-11e9-81ce-69b74fd7e64e | turn up the heat in the kitchen | word_dur_outlier | -55.115 |
| c26b2f70-4552-11e9-aa52-bf2189a03a60 | make the music louder | word_dur_outlier | -55.114 |
| 39aac640-44ea-11e9-a1ea-79ca03012c0e | increase the temperature in the washroom | word_dur_outlier | -55.101 |
| 26693250-45e0-11e9-81ce-69b74fd7e64e | get me my socks | word_dur_outlier | -55.096 |
| f497cbf0-44e1-11e9-bb82-bdba769643e7 | go get me my socks | long_lead_sil | -55.095 |
| 89381210-450f-11e9-9539-7f047cfe24d1 | turn the bedroom heat up | word_dur_outlier | -55.091 |
| d78ada90-444e-11e9-beaa-1f3e1eab7bff | lights on in the bedroom | word_dur_outlier | -55.079 |
| fc429570-44cc-11e9-a8b6-e96f2628bf65 | turn on the lights | word_dur_outlier | -55.074 |
| 44be3bc0-450d-11e9-9539-7f047cfe24d1 | increase the sound volume | word_dur_outlier | -55.06 |
| 1d6590c0-460f-11e9-bc65-55b32b211b66 | turn up the heat | word_dur_outlier | -55.059 |
| 9f90d2a0-447d-11e9-a9a5-5dbec3b8816a | turn the heat down in the washroom | word_dur_outlier | -55.058 |
| 6e325140-444e-11e9-beaa-1f3e1eab7bff | turn the temperature down | word_dur_outlier | -55.051 |
| 777b8dd0-4510-11e9-9539-7f047cfe24d1 | go get the newspaper | word_dur_outlier | -55.043 |
| 1eecb100-44d2-11e9-a8b6-e96f2628bf65 | could you increase the heating please | word_dur_outlier | -55.033 |
| 2b43ca80-447b-11e9-a9a5-5dbec3b8816a | i need to practice my english switch the language | word_dur_outlier | -55.02 |
| 0aa93e40-4598-11e9-bf4b-216bfa333ac2 | ok now switch the main language to english | word_dur_outlier | -55.007 |
| aafe43a0-44cf-11e9-a8b6-e96f2628bf65 | switch the lights on | word_dur_outlier | -55.001 |
| 419e0470-4517-11e9-9035-7943ec3b842a | ok now switch the main language to german | word_dur_outlier | -54.998 |
| 72845b40-45d8-11e9-81ce-69b74fd7e64e | get me the newspaper | word_dur_outlier | -54.989 |
| 8c6d0d40-452e-11e9-b1e4-e5985dca719e | bring the newspaper | word_dur_outlier | -54.988 |
| 74bbb960-45f3-11e9-aa19-e96346c3828f | more heat | word_dur_outlier | -54.974 |
| f5ec5a10-44ce-11e9-a8b6-e96f2628bf65 | go get the newspaper | word_dur_outlier | -54.96 |
| b8ee3740-4515-11e9-9035-7943ec3b842a | i couldn't hear anything turn up the volume | word_dur_outlier | -54.951 |
| 6c9f1030-44d4-11e9-a8b6-e96f2628bf65 | too loud | word_dur_outlier | -54.944 |
| 69499300-45d9-11e9-81ce-69b74fd7e64e | turn the bedroom heat up | word_dur_outlier | -54.937 |
| 4b63f5c0-4452-11e9-beaa-1f3e1eab7bff | could you decrease the heating | word_dur_outlier | -54.924 |
| 4b02e390-450e-11e9-9539-7f047cfe24d1 | it's too loud turn the volume down | word_dur_outlier | -54.92 |
| a80b0c90-44d5-11e9-a8b6-e96f2628bf65 | decrease the heating | word_dur_outlier | -54.918 |
| 509396f0-450a-11e9-9539-7f047cfe24d1 | turn the lights on | word_dur_outlier | -54.906 |
| 107355b0-45d7-11e9-81ce-69b74fd7e64e | turn down the heat in the washroom | word_dur_outlier | -54.903 |
| 1a3c2290-45d5-11e9-9992-dfba019cb646 | increase the sound volume | word_dur_outlier | -54.895 |
| 50fafdc0-452a-11e9-a843-8db76f4b5e29 | turn on the bathroom lights | word_dur_outlier | -54.89 |
| 87005b60-45dc-11e9-81ce-69b74fd7e64e | ok now switch the main language to chinese | word_dur_outlier | -54.889 |
| 853ef1c0-45db-11e9-81ce-69b74fd7e64e | could you increase the heating please | word_dur_outlier | -54.885 |
| 21ce6040-44ea-11e9-a1ea-79ca03012c0e | increase the temperature in the bedroom | word_dur_outlier | -54.883 |
| 6504b0b0-4505-11e9-a1ea-79ca03012c0e | turn down the temperature in the bedroom | target_phones_at_floor | -54.883 |
| bbf02030-4613-11e9-bc65-55b32b211b66 | turn up the temperature in the bedroom | word_dur_outlier | -54.878 |
| d2154b10-4528-11e9-a843-8db76f4b5e29 | bring the newspaper | word_dur_outlier | -54.874 |
| ece93ce0-447d-11e9-a9a5-5dbec3b8816a | bring me my socks | word_dur_outlier | -54.871 |
| 21ca3880-4611-11e9-bc65-55b32b211b66 | turn down the washroom temperature | word_dur_outlier | -54.871 |
| da6ea740-4517-11e9-9035-7943ec3b842a | lights on | word_dur_outlier | -54.871 |
| 438d0000-4513-11e9-9539-7f047cfe24d1 | turn the heat down | word_dur_outlier | -54.868 |
| 857a65b0-447e-11e9-a9a5-5dbec3b8816a | i need to practice my korean switch the language | word_dur_outlier | -54.858 |
| 8065e030-44cf-11e9-a8b6-e96f2628bf65 | turn off the washroom lights | word_dur_outlier | -54.851 |
| a2695e10-452d-11e9-b1e4-e5985dca719e | could you increase the heating please | word_dur_outlier | -54.807 |
| 18267860-4469-11e9-beaa-1f3e1eab7bff | ok now switch the main language to chinese | long_trail_sil | -54.806 |
| 57ae7460-4464-11e9-beaa-1f3e1eab7bff | turn on the kitchen lights | long_trail_sil | -54.795 |
| 669292b0-45c0-11e9-8ec0-7bf21d1cfe30 | turn off the lamp | word_dur_outlier | -54.779 |
| aec0bea0-45e7-11e9-b578-494a5b19ab8b | ok now switch the main language to korean | word_dur_outlier | -54.779 |
| e3ae56b0-4504-11e9-a1ea-79ca03012c0e | more heat | word_dur_outlier | -54.778 |
| 42821b10-4594-11e9-9600-8f19ade2128c | turn off the lights | word_dur_outlier | -54.777 |
| 2f8daac0-44df-11e9-a8b6-e96f2628bf65 | fetch the newspaper | word_dur_outlier | -54.759 |
| be096da0-45ef-11e9-aa19-e96346c3828f | bring me my socks | word_dur_outlier | -54.752 |
| 42895f50-459a-11e9-bf4b-216bfa333ac2 | turn the temperature down in the bathroom | word_dur_outlier | -54.74 |
| da17c2e0-4602-11e9-bc65-55b32b211b66 | turn on the lamp | word_dur_outlier | -54.736 |
| 3b0c52d0-457e-11e9-9600-8f19ade2128c | switch the lights off in the kitchen | word_dur_outlier | -54.728 |
| 7cef95c0-45ee-11e9-aa19-e96346c3828f | decrease the temperature in the washroom | word_dur_outlier | -54.727 |
| 12b2e590-444f-11e9-beaa-1f3e1eab7bff | turn the lights off in the kitchen | word_dur_outlier | -54.72 |
| 001ff180-44df-11e9-a8b6-e96f2628bf65 | switch the bedroom lights on | word_dur_outlier | -54.69 |
| 465c3520-44dd-11e9-a8b6-e96f2628bf65 | turn up the heat in the washroom | word_dur_outlier | -54.665 |
| 7e34ca30-44e1-11e9-bb82-bdba769643e7 | turn down the heat in the washroom | word_dur_outlier | -54.661 |
| f988f740-451a-11e9-9035-7943ec3b842a | turn the lights off in the kitchen | word_dur_outlier | -54.661 |
| 2dbe6b60-4513-11e9-9539-7f047cfe24d1 | increase the heating in the washroom | word_dur_outlier | -54.653 |
| 9604a4d0-45d8-11e9-81ce-69b74fd7e64e | bring me my socks | word_dur_outlier | -54.652 |
| 08d2b0f0-44d1-11e9-a8b6-e96f2628bf65 | fetch the newspaper | word_dur_outlier | -54.645 |
| 31d9a390-4450-11e9-beaa-1f3e1eab7bff | too loud | word_dur_outlier | -54.644 |
| 9f629fa0-44de-11e9-a8b6-e96f2628bf65 | decrease the heating in the washroom | word_dur_outlier | -54.636 |
| 66824ca0-44dc-11e9-a8b6-e96f2628bf65 | could you increase the heating please | word_dur_outlier | -54.627 |
| 1e4f29c0-44d8-11e9-a8b6-e96f2628bf65 | i need to practice my german switch the language | word_dur_outlier | -54.608 |
| 3c3d7250-44da-11e9-a8b6-e96f2628bf65 | turn off the kitchen lights | word_dur_outlier | -54.607 |
| b3299e00-459a-11e9-bf4b-216bfa333ac2 | set language to chinese | word_dur_outlier | -54.601 |
| 35280940-4466-11e9-beaa-1f3e1eab7bff | bring me some juice | word_dur_outlier | -54.595 |
| 8ab00480-44ed-11e9-a1ea-79ca03012c0e | increase the heating in the kitchen | word_dur_outlier | -54.568 |
| ba92fe80-44d1-11e9-a8b6-e96f2628bf65 | turn the temperature down | word_dur_outlier | -54.566 |
| 81a95120-44d9-11e9-a8b6-e96f2628bf65 | lights on in the kitchen | word_dur_outlier | -54.563 |
| eca64b90-44ed-11e9-a1ea-79ca03012c0e | increase the temperature in the bathroom | word_dur_outlier | -54.559 |
| 87b638e0-4613-11e9-bc65-55b32b211b66 | it's too loud turn it down | word_dur_outlier | -54.551 |
| 4b6de5f0-4504-11e9-a1ea-79ca03012c0e | switch off the lights in the bedroom | word_dur_outlier | -54.545 |
| 1c27daf0-44ee-11e9-a1ea-79ca03012c0e | decrease the temperature in the kitchen | word_dur_outlier | -54.542 |
| 894de740-444f-11e9-beaa-1f3e1eab7bff | turn it up | word_dur_outlier | -54.541 |
| 03be0660-450c-11e9-9539-7f047cfe24d1 | switch the bedroom lights on | word_dur_outlier | -54.541 |
| ba874740-44e8-11e9-a1ea-79ca03012c0e | switch the lights on | word_dur_outlier | -54.537 |
| 0c64a610-45e9-11e9-b578-494a5b19ab8b | this video sound is too low turn up the volume | word_dur_outlier | -54.536 |
| 053ff930-4511-11e9-9539-7f047cfe24d1 | turn down the heat in the washroom | word_dur_outlier | -54.528 |
| a3d22110-4415-11e9-85a0-dd11eb2f13b6 | decrease the temperature in the bathroom | word_dur_outlier | -54.513 |
| b4ff9400-447d-11e9-a9a5-5dbec3b8816a | turn down the heat in the bathroom | word_dur_outlier | -54.508 |
| ffaf51a0-446b-11e9-beaa-1f3e1eab7bff | go get the newspaper | word_dur_outlier | -54.501 |
| 2ec04c40-4469-11e9-beaa-1f3e1eab7bff | set my phone's language to english | word_dur_outlier | -54.488 |
| 2e3d5920-45f4-11e9-aa19-e96346c3828f | decrease the temperature in the bedroom | word_dur_outlier | -54.487 |
| 50752fc0-44d9-11e9-a8b6-e96f2628bf65 | switch off the lamp | word_dur_outlier | -54.471 |
| 9d147370-44ea-11e9-a1ea-79ca03012c0e | decrease the temperature in the bedroom | word_dur_outlier | -54.47 |
| a08ae360-45d8-11e9-81ce-69b74fd7e64e | bring my socks | word_dur_outlier | -54.458 |
| 6bc823b0-447d-11e9-a9a5-5dbec3b8816a | decrease the temperature in the kitchen | word_dur_outlier | -54.455 |
| 23a4ab70-452d-11e9-b1e4-e5985dca719e | switch off the washroom lights | word_dur_outlier | -54.446 |
| 9fbf5eb0-4467-11e9-beaa-1f3e1eab7bff | that's too quiet | word_dur_outlier | -54.445 |
| 96357c50-4479-11e9-a9a5-5dbec3b8816a | could you increase the heating please | word_dur_outlier | -54.435 |
| 772af270-4534-11e9-b1e4-e5985dca719e | fetch the newspaper | word_dur_outlier | -54.427 |
| c89322f0-4510-11e9-9539-7f047cfe24d1 | decrease the temperature in the kitchen | word_dur_outlier | -54.426 |
| 397b4dc0-45da-11e9-81ce-69b74fd7e64e | lights on in the bedroom | word_dur_outlier | -54.423 |
| de8edbb0-4508-11e9-9539-7f047cfe24d1 | turn the lights on in the kitchen | word_dur_outlier | -54.415 |
| fa2dca60-4478-11e9-a9a5-5dbec3b8816a | switch the lights off in the kitchen | word_dur_outlier | -54.387 |
| 95ffc0f0-4466-11e9-beaa-1f3e1eab7bff | set my phone's language to chinese | word_dur_outlier | -54.371 |
| 4e447c70-447e-11e9-a9a5-5dbec3b8816a | ok now switch the main language to chinese | word_dur_outlier | -54.369 |
| 86673ea0-44ea-11e9-a1ea-79ca03012c0e | decrease the heating in the kitchen | word_dur_outlier | -54.363 |
| 7efc4a00-450f-11e9-9539-7f047cfe24d1 | turn up the temperature in the bedroom | target_phones_at_floor | -54.36 |
| bcb84df0-446d-11e9-beaa-1f3e1eab7bff | turn the temperature up in the bathroom | word_dur_outlier | -54.352 |
| 87ee61b0-45d8-11e9-81ce-69b74fd7e64e | get me some juice | word_dur_outlier | -54.35 |
| d9aa50d0-449e-11e9-a9a5-5dbec3b8816a | turn the heat down in the kitchen | word_dur_outlier | -54.341 |
| 72a687f0-44d5-11e9-a8b6-e96f2628bf65 | turn up the heat in the bathroom | word_dur_outlier | -54.34 |
| 637a7400-4451-11e9-beaa-1f3e1eab7bff | decrease the temperature in the washroom | word_dur_outlier | -54.334 |
| 36e854a0-451b-11e9-9035-7943ec3b842a | turn the temperature down in the washroom | word_dur_outlier | -54.328 |
| 94a5ff50-4450-11e9-beaa-1f3e1eab7bff | decrease the temperature in the washroom | word_dur_outlier | -54.327 |
| f32f4e80-45e2-11e9-81ce-69b74fd7e64e | set my phone's language to english | word_dur_outlier | -54.326 |
| ecdad740-4478-11e9-a9a5-5dbec3b8816a | switch the lights off | word_dur_outlier | -54.324 |
| b74f9720-4480-11e9-a9a5-5dbec3b8816a | turn up the heat in the washroom | word_dur_outlier | -54.317 |
| 7609a6f0-4513-11e9-9539-7f047cfe24d1 | turn the lights on in the kitchen | word_dur_outlier | -54.316 |
| 4e65ea50-4482-11e9-a9a5-5dbec3b8816a | switch off the washroom lights | word_dur_outlier | -54.309 |
| 89660890-460f-11e9-bc65-55b32b211b66 | turn on the washroom lights | word_dur_outlier | -54.299 |
| 9ff72960-44dc-11e9-a8b6-e96f2628bf65 | increase the heating in the kitchen | word_dur_outlier | -54.297 |
| f01e1e50-451b-11e9-9035-7943ec3b842a | ok now switch the main language to english | word_dur_outlier | -54.289 |
| 74606b30-444c-11e9-beaa-1f3e1eab7bff | less heat | word_dur_outlier | -54.278 |
| 685f2fb0-44ec-11e9-a1ea-79ca03012c0e | switch the lights on | word_dur_outlier | -54.277 |
| f2170d50-4509-11e9-9539-7f047cfe24d1 | turn the bedroom heat up | target_phones_at_floor | -54.268 |
| 580fb240-4598-11e9-bf4b-216bfa333ac2 | turn down the volume | target_phones_at_floor | -54.265 |
| 675ad480-44eb-11e9-a1ea-79ca03012c0e | get me my socks | word_dur_outlier | -54.258 |
| 37aef970-44ee-11e9-a1ea-79ca03012c0e | decrease the temperature in the bedroom | word_dur_outlier | -54.247 |
| 2d57b2f0-4516-11e9-9035-7943ec3b842a | turn up the heat in the washroom | word_dur_outlier | -54.245 |
| 40197270-4476-11e9-a9a5-5dbec3b8816a | decrease the heating in the bedroom | word_dur_outlier | -54.234 |
| 2ac01100-447a-11e9-a9a5-5dbec3b8816a | decrease the temperature in the kitchen | word_dur_outlier | -54.231 |
| ccccefb0-454a-11e9-aa52-bf2189a03a60 | reduce audio volume | word_dur_outlier | -54.222 |
| d7cd6e20-44d8-11e9-a8b6-e96f2628bf65 | turn the heat up | word_dur_outlier | -54.212 |
| 8031f320-4578-11e9-9600-8f19ade2128c | turn the temperature up | target_phones_at_floor | -54.202 |
| 0110f8e0-453a-11e9-b1e4-e5985dca719e | turn the kitchen temperature down | word_dur_outlier | -54.201 |
| 4def7f60-4512-11e9-9539-7f047cfe24d1 | bring me my socks | word_dur_outlier | -54.195 |
| fcc314a0-450f-11e9-9539-7f047cfe24d1 | decrease the heating in the kitchen | long_trail_sil | -54.191 |
| 8fac7db0-4466-11e9-beaa-1f3e1eab7bff | ok now switch the main language to korean | word_dur_outlier | -54.184 |
| d9c35aa0-44ec-11e9-a1ea-79ca03012c0e | switch off the lights in the bedroom | word_dur_outlier | -54.179 |
| 0ff5e2c0-459f-11e9-bf4b-216bfa333ac2 | ok now switch the main language to german | word_dur_outlier | -54.175 |
| 5709a770-44e9-11e9-a1ea-79ca03012c0e | switch off the washroom lights | word_dur_outlier | -54.174 |
| f41beac0-4519-11e9-9035-7943ec3b842a | turn up the heat in the kitchen | word_dur_outlier | -54.17 |
| 97b057b0-44d5-11e9-a8b6-e96f2628bf65 | less heat | word_dur_outlier | -54.165 |
| ed335c90-45ee-11e9-aa19-e96346c3828f | it's too loud turn the volume down | word_dur_outlier | -54.152 |
| 6a687d40-45e9-11e9-b578-494a5b19ab8b | i need to practice my chinese switch the language | word_dur_outlier | -54.144 |
| 7d6cc7a0-44d3-11e9-a8b6-e96f2628bf65 | turn it up | word_dur_outlier | -54.135 |
| 97ae2440-4516-11e9-9035-7943ec3b842a | turn the heat down in the washroom | target_phones_at_floor | -54.126 |
| 9969cdf0-4419-11e9-85a0-dd11eb2f13b6 | louder please | word_dur_outlier | -54.121 |
| dddbe810-4608-11e9-bc65-55b32b211b66 | turn the temperature down in the bathroom | word_dur_outlier | -54.118 |
| 77d96670-452a-11e9-a843-8db76f4b5e29 | fetch the newspaper | word_dur_outlier | -54.114 |
| af3bbde0-44dd-11e9-a8b6-e96f2628bf65 | increase the heating in the bathroom | word_dur_outlier | -54.109 |
| 7099a5e0-4562-11e9-9600-8f19ade2128c | turn the temperature in the bedroom down | word_dur_outlier | -54.093 |
| 26f21930-4563-11e9-9600-8f19ade2128c | bring me my shoes | word_dur_outlier | -54.092 |
| 40692760-44ea-11e9-a1ea-79ca03012c0e | turn up the bathroom temperature | word_dur_outlier | -54.091 |
| 894e6720-4539-11e9-b1e4-e5985dca719e | increase the temperature in the kitchen | word_dur_outlier | -54.083 |
| 8c300680-4479-11e9-a9a5-5dbec3b8816a | increase the temperature | word_dur_outlier | -54.076 |
| 7919a610-4513-11e9-9539-7f047cfe24d1 | switch on the lights in the kitchen | word_dur_outlier | -54.07 |
| b83e9b10-457d-11e9-9600-8f19ade2128c | turn the lights on | target_phones_at_floor | -54.049 |
| 1e20e8d0-450f-11e9-9539-7f047cfe24d1 | increase the heating in the bedroom | word_dur_outlier | -54.039 |
| 110434f0-45e0-11e9-81ce-69b74fd7e64e | get me some juice | word_dur_outlier | -54.037 |
| 1cd76590-44d2-11e9-a8b6-e96f2628bf65 | turn the lamp off | word_dur_outlier | -54.035 |
| b37e2d20-441a-11e9-85a0-dd11eb2f13b6 | could you decrease the heating please | word_dur_outlier | -54.032 |
| 8c0cc8c0-45c6-11e9-8ec0-7bf21d1cfe30 | turn down the heat in the bathroom | word_dur_outlier | -54.028 |
| 75ff3ac0-44d3-11e9-a8b6-e96f2628bf65 | turn sound up | word_dur_outlier | -54.021 |
| aeb700b0-44e1-11e9-bb82-bdba769643e7 | i need to practice my chinese switch the language | word_dur_outlier | -54.017 |
| 39efca90-4613-11e9-bc65-55b32b211b66 | i can't hear that | word_dur_outlier | -54.016 |
| e49a1870-4513-11e9-9539-7f047cfe24d1 | turn the bedroom lights off | word_dur_outlier | -54.013 |
| 2c421de0-450e-11e9-9539-7f047cfe24d1 | decrease the volume | word_dur_outlier | -53.99 |
| 348cdbe0-4480-11e9-a9a5-5dbec3b8816a | lights off in the washroom | word_dur_outlier | -53.973 |
| e17cd8e0-44d1-11e9-a8b6-e96f2628bf65 | play | word_dur_outlier | -53.973 |
| 1edb1580-4469-11e9-beaa-1f3e1eab7bff | ok now switch the main language to korean | word_dur_outlier | -53.969 |
| 03592c80-447c-11e9-a9a5-5dbec3b8816a | switch the lights off | word_dur_outlier | -53.948 |
| 815911f0-4610-11e9-bc65-55b32b211b66 | turn up the heat in the kitchen | target_phones_at_floor | -53.94 |
| 826dc0a0-45ec-11e9-aa19-e96346c3828f | turn up the heat | word_dur_outlier | -53.922 |
| 129cda80-45d9-11e9-81ce-69b74fd7e64e | set my phone's language to chinese | word_dur_outlier | -53.919 |
| a3705ab0-4515-11e9-9035-7943ec3b842a | increase the sound | word_dur_outlier | -53.913 |
| 9a2ce5d0-4598-11e9-bf4b-216bfa333ac2 | turn on the kitchen lights | target_phones_at_floor | -53.909 |
| 355be940-4510-11e9-9539-7f047cfe24d1 | turn the heat down in the washroom | word_dur_outlier | -53.909 |
| 1cc0b1d0-44e9-11e9-a1ea-79ca03012c0e | turn the lights off in the kitchen | word_dur_outlier | -53.907 |
| c1f6eb90-45db-11e9-81ce-69b74fd7e64e | turn the temperature in the bedroom up | word_dur_outlier | -53.905 |
| a42ccea0-459e-11e9-bf4b-216bfa333ac2 | decrease the temperature in the bathroom | word_dur_outlier | -53.901 |
| 9dbf0b80-450f-11e9-9539-7f047cfe24d1 | turn up the heat in the washroom | word_dur_outlier | -53.901 |
| 7b801100-450e-11e9-9539-7f047cfe24d1 | turn the kitchen temperature up | word_dur_outlier | -53.901 |
| 18ac3c00-44de-11e9-a8b6-e96f2628bf65 | turn the heat down in the kitchen | word_dur_outlier | -53.895 |
| 319b69a0-4472-11e9-a9a5-5dbec3b8816a | turn up the heat in the washroom | word_dur_outlier | -53.889 |
| 92391f20-452e-11e9-b1e4-e5985dca719e | go get the newspaper | word_dur_outlier | -53.881 |
| 232938b0-4513-11e9-9539-7f047cfe24d1 | turn down the volume | word_dur_outlier | -53.878 |
| 3f703ee0-44de-11e9-a8b6-e96f2628bf65 | turn the temperature in the bedroom down | word_dur_outlier | -53.857 |
| 90612b70-44d9-11e9-a8b6-e96f2628bf65 | switch the kitchen lights on | word_dur_outlier | -53.854 |
| efb17470-4508-11e9-9539-7f047cfe24d1 | turn on the lights in the bedroom | word_dur_outlier | -53.835 |
| 14448db0-45f2-11e9-aa19-e96346c3828f | turn the lights off | word_dur_outlier | -53.834 |
| 52f1cee0-44e1-11e9-bb82-bdba769643e7 | ok now switch the main language to english | word_dur_outlier | -53.824 |
| d77bf0f0-4513-11e9-9539-7f047cfe24d1 | switch the lights off in the kitchen | word_dur_outlier | -53.807 |
| 8c097910-4434-11e9-beaa-1f3e1eab7bff | turn the temperature up in the washroom | target_phones_at_floor | -53.802 |
| 534f5d10-4632-11e9-bc65-55b32b211b66 | increase the heating in the washroom | target_phones_at_floor | -53.798 |
| 8776bb80-45ea-11e9-b578-494a5b19ab8b | turn the temperature down in the bathroom | word_dur_outlier | -53.786 |
| 00234f30-45d7-11e9-81ce-69b74fd7e64e | turn up the temperature in the bedroom | word_dur_outlier | -53.766 |
| cfb9bac0-451b-11e9-9035-7943ec3b842a | ok now switch the main language to english | word_dur_outlier | -53.726 |
| 9a18b750-4434-11e9-beaa-1f3e1eab7bff | turn up the bathroom temperature | target_phones_at_floor | -53.724 |
| 3ea57b50-45cf-11e9-9992-dfba019cb646 | could you increase the heating please | word_dur_outlier | -53.72 |
| dd2a0ff0-45d6-11e9-81ce-69b74fd7e64e | turn up the temperature in the kitchen | word_dur_outlier | -53.697 |
| fc6aabb0-4520-11e9-a843-8db76f4b5e29 | turn the heat up in the bathroom | word_dur_outlier | -53.692 |
| 5a1b7850-450a-11e9-9539-7f047cfe24d1 | switch off the lights | word_dur_outlier | -53.692 |
| c7211db0-4613-11e9-bc65-55b32b211b66 | turn the bedroom heat up | target_phones_at_floor | -53.674 |
| 00fa2b70-450c-11e9-9539-7f047cfe24d1 | switch on the lights in the bedroom | word_dur_outlier | -53.674 |
| e78b8520-44e9-11e9-a1ea-79ca03012c0e | could you increase the heating | word_dur_outlier | -53.656 |
| d6ff5180-4450-11e9-beaa-1f3e1eab7bff | increase the heating in the washroom | word_dur_outlier | -53.656 |
| bf2866b0-4535-11e9-b1e4-e5985dca719e | set my phone's language to german | word_dur_outlier | -53.648 |
| 8c41b680-4539-11e9-b1e4-e5985dca719e | increase the heating in the kitchen | word_dur_outlier | -53.647 |
| d4892a70-459a-11e9-bf4b-216bfa333ac2 | set my phone's language to german | word_dur_outlier | -53.646 |
| 1d886760-45d5-11e9-9992-dfba019cb646 | i need volume | word_dur_outlier | -53.632 |
| 2d070840-44d1-11e9-a8b6-e96f2628bf65 | switch the language | word_dur_outlier | -53.621 |
| 0260a0d0-452e-11e9-b1e4-e5985dca719e | increase the heating in the bathroom | word_dur_outlier | -53.62 |
| fba05010-44ce-11e9-a8b6-e96f2628bf65 | get me some juice | word_dur_outlier | -53.618 |
| 0fcdd820-447d-11e9-a9a5-5dbec3b8816a | increase the temperature in the washroom | word_dur_outlier | -53.605 |
| f8921510-45d3-11e9-9992-dfba019cb646 | switch off the lights | word_dur_outlier | -53.603 |
| df929c70-44ce-11e9-a8b6-e96f2628bf65 | decrease the temperature in the bathroom | word_dur_outlier | -53.594 |
| 0de667e0-4598-11e9-bf4b-216bfa333ac2 | turn the volume up | word_dur_outlier | -53.58 |
| 572dbd20-44dc-11e9-a8b6-e96f2628bf65 | could you increase the heating | word_dur_outlier | -53.575 |
| 9ae8c050-45db-11e9-81ce-69b74fd7e64e | turn up the temperature in the kitchen | word_dur_outlier | -53.567 |
| 4e7f9d70-45ee-11e9-aa19-e96346c3828f | turn the temperature in the bedroom down | word_dur_outlier | -53.561 |
| fd54b6d0-44ce-11e9-a8b6-e96f2628bf65 | bring some juice | word_dur_outlier | -53.553 |
| 97d84700-4612-11e9-bc65-55b32b211b66 | turn the kitchen lights on | target_phones_at_floor | -53.547 |
| 01eb6b70-451b-11e9-9035-7943ec3b842a | switch the lights off in the kitchen | word_dur_outlier | -53.542 |
| 3f11e6e0-450d-11e9-9539-7f047cfe24d1 | increase the volume | word_dur_outlier | -53.536 |
| fde71e10-4516-11e9-9035-7943ec3b842a | get me my shoes | word_dur_outlier | -53.523 |
| b5ea3eb0-4518-11e9-9035-7943ec3b842a | turn off the lamp | word_dur_outlier | -53.515 |
| 70049d00-450e-11e9-9539-7f047cfe24d1 | turn up the temperature in the kitchen | word_dur_outlier | -53.51 |
| 277efc40-4529-11e9-a843-8db76f4b5e29 | could you increase the heating | word_dur_outlier | -53.507 |
| ddcdb850-4539-11e9-b1e4-e5985dca719e | increase the temperature in the bathroom | word_dur_outlier | -53.468 |
| ece95e50-4509-11e9-9539-7f047cfe24d1 | turn the temperature in the bedroom up | target_phones_at_floor | -53.466 |
| 06c6a730-4477-11e9-a9a5-5dbec3b8816a | ok now switch the main language to chinese | word_dur_outlier | -53.458 |
| f12f5da0-45d3-11e9-9992-dfba019cb646 | turn off the music | word_dur_outlier | -53.456 |
| 7cd716d0-4611-11e9-bc65-55b32b211b66 | bring some juice | word_dur_outlier | -53.45 |
| 9c2a0210-455b-11e9-aa52-bf2189a03a60 | turn the heat up in the bathroom | word_dur_outlier | -53.447 |
| bd6ca400-44d4-11e9-a8b6-e96f2628bf65 | more heat | word_dur_outlier | -53.442 |
| c8ce74e0-4529-11e9-a843-8db76f4b5e29 | make it cooler | word_dur_outlier | -53.437 |
| 4c5bddb0-452b-11e9-a843-8db76f4b5e29 | i need to practice my korean switch the language | word_dur_outlier | -53.431 |
| b73b8d30-4470-11e9-a9a5-5dbec3b8816a | lower the volume | word_dur_outlier | -53.43 |
| 8c0db380-4610-11e9-bc65-55b32b211b66 | turn up the temperature in the bedroom | word_dur_outlier | -53.419 |
| b5d40f70-4598-11e9-bf4b-216bfa333ac2 | turn volume up | word_dur_outlier | -53.415 |
| 9a63d9f0-450c-11e9-9539-7f047cfe24d1 | lights off in the bedroom | word_dur_outlier | -53.407 |
| c2b64820-45d4-11e9-9992-dfba019cb646 | switch the lights off in the kitchen | word_dur_outlier | -53.397 |
| 21b790d0-44d2-11e9-a8b6-e96f2628bf65 | switch off the lamp | word_dur_outlier | -53.394 |
| 2c7f6ab0-446e-11e9-beaa-1f3e1eab7bff | bring the newspaper | word_dur_outlier | -53.389 |
| 9cc34730-44df-11e9-a8b6-e96f2628bf65 | switch languages | word_dur_outlier | -53.372 |
| 42ef8950-44d8-11e9-a8b6-e96f2628bf65 | pause | word_dur_outlier | -53.365 |
| bfc07f00-4598-11e9-bf4b-216bfa333ac2 | turn on the washroom lights | word_dur_outlier | -53.349 |
| 1a8a9520-452f-11e9-b1e4-e5985dca719e | i need to practice my korean switch the language | word_dur_outlier | -53.347 |
| 21869710-45d5-11e9-9992-dfba019cb646 | increase the sound | word_dur_outlier | -53.346 |
| 7b3777c0-45e9-11e9-b578-494a5b19ab8b | turn the washroom lights off | word_dur_outlier | -53.328 |
| b9a1f080-450d-11e9-9539-7f047cfe24d1 | decrease volume | word_dur_outlier | -53.316 |
| fdef2dd0-44e9-11e9-a1ea-79ca03012c0e | increase the temperature in the kitchen | word_dur_outlier | -53.308 |
| 5556b770-4411-11e9-85a0-dd11eb2f13b6 | switch on the lights | word_dur_outlier | -53.304 |
| 80913fd0-45e9-11e9-b578-494a5b19ab8b | turn on the lights | word_dur_outlier | -53.304 |
| ca6cf100-44d9-11e9-a8b6-e96f2628bf65 | lights on in the bedroom | word_dur_outlier | -53.294 |
| 759d5590-44dc-11e9-a8b6-e96f2628bf65 | more heat | word_dur_outlier | -53.291 |
| f1e134c0-4610-11e9-bc65-55b32b211b66 | turn the kitchen temperature down | target_phones_at_floor | -53.286 |
| e8794930-45e9-11e9-b578-494a5b19ab8b | turn the kitchen temperature up | word_dur_outlier | -53.286 |
| 470255f0-45ea-11e9-b578-494a5b19ab8b | turn down the temperature in the kitchen | word_dur_outlier | -53.286 |
| 123feeb0-452f-11e9-b1e4-e5985dca719e | i need to practice my chinese switch the language | word_dur_outlier | -53.282 |
| 535ad310-44a3-11e9-a9a5-5dbec3b8816a | go get me my shoes | word_dur_outlier | -53.281 |
| 26df2ef0-441a-11e9-85a0-dd11eb2f13b6 | increase the heating | word_dur_outlier | -53.26 |
| 6d957fe0-455d-11e9-aa52-bf2189a03a60 | use a different language | word_dur_outlier | -53.247 |
| 919cbe80-4472-11e9-a9a5-5dbec3b8816a | turn down the temperature in the bedroom | word_dur_outlier | -53.234 |
| f24fb530-45e8-11e9-b578-494a5b19ab8b | go get me my shoes | word_dur_outlier | -53.213 |
| 7d92c780-45d6-11e9-81ce-69b74fd7e64e | too loud | word_dur_outlier | -53.211 |
| 99cafba0-45d8-11e9-81ce-69b74fd7e64e | get me my socks | word_dur_outlier | -53.205 |
| 7304a130-444b-11e9-beaa-1f3e1eab7bff | switch the kitchen lights on | word_dur_outlier | -53.204 |
| d7a124c0-45da-11e9-81ce-69b74fd7e64e | turn sound up | word_dur_outlier | -53.196 |
| 57eb1c40-4535-11e9-b1e4-e5985dca719e | set language to korean | word_dur_outlier | -53.183 |
| 8660f2e0-4533-11e9-b1e4-e5985dca719e | increase the temperature in the washroom | word_dur_outlier | -53.164 |
| e42094c0-44e9-11e9-a1ea-79ca03012c0e | increase the heating | word_dur_outlier | -53.159 |
| 27ac9330-44ed-11e9-a1ea-79ca03012c0e | i need to hear this increase the volume | word_dur_outlier | -53.149 |
| 465854d0-44ee-11e9-a1ea-79ca03012c0e | turn the temperature down in the washroom | word_dur_outlier | -53.134 |
| 4126b7e0-45e3-11e9-81ce-69b74fd7e64e | increase the temperature in the kitchen | word_dur_outlier | -53.131 |
| dc099bc0-44d9-11e9-a8b6-e96f2628bf65 | turn on the washroom lights | word_dur_outlier | -53.125 |
| 6f621350-447d-11e9-a9a5-5dbec3b8816a | decrease the heating in the kitchen | word_dur_outlier | -53.117 |
| e88837f0-45d6-11e9-81ce-69b74fd7e64e | increase the temperature in the kitchen | word_dur_outlier | -53.109 |
| b9a1e860-447c-11e9-a9a5-5dbec3b8816a | could you increase the heating | word_dur_outlier | -53.108 |
| 711ccb20-450b-11e9-9539-7f047cfe24d1 | lights on in the kitchen | word_dur_outlier | -53.102 |
| d8856fb0-4529-11e9-a843-8db76f4b5e29 | could you decrease the heating | word_dur_outlier | -53.099 |
| a4dd3890-444e-11e9-beaa-1f3e1eab7bff | turn the lights on in the kitchen | word_dur_outlier | -53.096 |
| 8e834db0-446b-11e9-beaa-1f3e1eab7bff | turn the heat up in the bathroom | word_dur_outlier | -53.089 |
| fe25bf90-45d8-11e9-81ce-69b74fd7e64e | ok now switch the main language to chinese | word_dur_outlier | -53.089 |
| 92d98760-453a-11e9-b1e4-e5985dca719e | bring juice | word_dur_outlier | -53.072 |
| fee53a80-44d1-11e9-a8b6-e96f2628bf65 | turn on the lamp | word_dur_outlier | -53.06 |
| d5ef9670-45d5-11e9-9992-dfba019cb646 | turn it down | word_dur_outlier | -53.051 |
| 32124e40-44e9-11e9-a1ea-79ca03012c0e | turn off the lights in the bedroom | word_dur_outlier | -53.04 |
| 8160c770-457e-11e9-9600-8f19ade2128c | this video sound is too low turn up the volume | word_dur_outlier | -53.035 |
| 2d72af70-44de-11e9-a8b6-e96f2628bf65 | decrease the heating in the kitchen | word_dur_outlier | -53.034 |
| 905dfd80-44e1-11e9-bb82-bdba769643e7 | set my phone's language to german | word_dur_outlier | -53.029 |
| b3117510-447c-11e9-a9a5-5dbec3b8816a | increase the temperature | word_dur_outlier | -53.026 |
| 9d988710-4467-11e9-beaa-1f3e1eab7bff | too quiet | word_dur_outlier | -53.009 |
| b1c807a0-4599-11e9-bf4b-216bfa333ac2 | increase the temperature in the bedroom | target_phones_at_floor | -53.002 |
| d5bd5230-452d-11e9-b1e4-e5985dca719e | increase the heating in the bedroom | word_dur_outlier | -53.001 |
| a6818cc0-44dd-11e9-a8b6-e96f2628bf65 | increase the temperature in the bathroom | word_dur_outlier | -53.001 |
| f90d01c0-4520-11e9-a843-8db76f4b5e29 | turn up the heat in the bathroom | word_dur_outlier | -52.987 |
| 3e05def0-45da-11e9-81ce-69b74fd7e64e | ok now switch the main language to chinese | word_dur_outlier | -52.987 |
| df0aa820-4518-11e9-9035-7943ec3b842a | turn on the lights in the bedroom | word_dur_outlier | -52.987 |
| f3df5e40-45da-11e9-81ce-69b74fd7e64e | increase the sound volume | word_dur_outlier | -52.987 |
| f2f8e8f0-45a5-11e9-bf4b-216bfa333ac2 | get me my socks | word_dur_outlier | -52.987 |
| 8e82e600-450f-11e9-9539-7f047cfe24d1 | turn the heat up in the washroom | word_dur_outlier | -52.979 |
| 1e8fed30-44e1-11e9-bb82-bdba769643e7 | ok now switch the main language to korean | word_dur_outlier | -52.972 |
| 9ad5acd0-4483-11e9-a9a5-5dbec3b8816a | ok now switch the main language to chinese | word_dur_outlier | -52.971 |
| f9ba6a50-44d4-11e9-a8b6-e96f2628bf65 | turn the heat up in the kitchen | word_dur_outlier | -52.964 |
| d13de530-44d8-11e9-a8b6-e96f2628bf65 | turn up the heat | word_dur_outlier | -52.956 |
| 9810ff40-441a-11e9-85a0-dd11eb2f13b6 | increase the heating in the bathroom | word_dur_outlier | -52.953 |
| f33ba2e0-44d7-11e9-a8b6-e96f2628bf65 | set my phone's language to german | word_dur_outlier | -52.938 |
| 86eac6b0-450f-11e9-9539-7f047cfe24d1 | turn the temperature up in the washroom | word_dur_outlier | -52.925 |
| ef790020-44d8-11e9-a8b6-e96f2628bf65 | turn down the heat | word_dur_outlier | -52.898 |
| cfd27320-447c-11e9-a9a5-5dbec3b8816a | increase the temperature in the kitchen | word_dur_outlier | -52.886 |
| b2ed0e70-44cf-11e9-a8b6-e96f2628bf65 | turn the sound up | word_dur_outlier | -52.886 |
| b291f470-45f3-11e9-aa19-e96346c3828f | turn up the washroom temperature | word_dur_outlier | -52.881 |
| 152397c0-455d-11e9-aa52-bf2189a03a60 | bring newspaper | word_dur_outlier | -52.878 |
| c0317150-447c-11e9-a9a5-5dbec3b8816a | make it hotter | word_dur_outlier | -52.865 |
| 6b71e890-44d9-11e9-a8b6-e96f2628bf65 | switch on the kitchen lights | word_dur_outlier | -52.862 |
| d2d4c9e0-457d-11e9-9600-8f19ade2128c | turn up the temperature | word_dur_outlier | -52.857 |
| 601b8c70-4610-11e9-bc65-55b32b211b66 | increase the heating | word_dur_outlier | -52.846 |
| fd8b2480-459c-11e9-bf4b-216bfa333ac2 | get me some juice | word_dur_outlier | -52.841 |
| 2cde26b0-44d5-11e9-a8b6-e96f2628bf65 | increase the temperature in the bedroom | word_dur_outlier | -52.827 |
| 59da17a0-450c-11e9-9539-7f047cfe24d1 | switch the lights off | word_dur_outlier | -52.824 |
| 8f0c4b70-4479-11e9-a9a5-5dbec3b8816a | increase the heating | word_dur_outlier | -52.823 |
| 814591d0-44cf-11e9-a8b6-e96f2628bf65 | turn the temperature up | word_dur_outlier | -52.813 |
| 7c4fa850-4556-11e9-aa52-bf2189a03a60 | turn the heat up in the washroom | word_dur_outlier | -52.813 |
| d6f40f80-4614-11e9-bc65-55b32b211b66 | bring my shoes | word_dur_outlier | -52.804 |
| 47230130-44d5-11e9-a8b6-e96f2628bf65 | turn up the heat in the washroom | word_dur_outlier | -52.795 |
| 8c67f9a0-452d-11e9-b1e4-e5985dca719e | far too loud | word_dur_outlier | -52.789 |
| 93f0f750-45e9-11e9-b578-494a5b19ab8b | decrease audio volume | word_dur_outlier | -52.776 |
| a5f7cab0-44da-11e9-a8b6-e96f2628bf65 | switch off the washroom lights | word_dur_outlier | -52.769 |
| 5f7133d0-452d-11e9-b1e4-e5985dca719e | i couldn't hear anything turn up the volume | word_dur_outlier | -52.762 |
| f0e68f60-4413-11e9-85a0-dd11eb2f13b6 | turn the heat up in the washroom | target_phones_at_floor | -52.745 |
| f0172a80-460d-11e9-bc65-55b32b211b66 | turn up the heat in the kitchen | word_dur_outlier | -52.742 |
| 1c6e70f0-44da-11e9-a8b6-e96f2628bf65 | switch on the bathroom lights | word_dur_outlier | -52.74 |
| 372d8150-44d6-11e9-a8b6-e96f2628bf65 | turn down the heat in the washroom | word_dur_outlier | -52.731 |
| 074b9b10-45ea-11e9-b578-494a5b19ab8b | increase the temperature in the bedroom | word_dur_outlier | -52.729 |
| 76813b80-4611-11e9-bc65-55b32b211b66 | bring me some juice | word_dur_outlier | -52.722 |
| e1d0db90-44ed-11e9-a1ea-79ca03012c0e | turn up the heat in the bathroom | word_dur_outlier | -52.718 |
| 7c3e41e0-4453-11e9-beaa-1f3e1eab7bff | switch the bedroom lights on | word_dur_outlier | -52.714 |
| c4515930-44d1-11e9-a8b6-e96f2628bf65 | turn down the heat | word_dur_outlier | -52.692 |
| bfe14bb0-450f-11e9-9539-7f047cfe24d1 | turn down the bedroom heat | word_dur_outlier | -52.681 |
| 5466e910-44e9-11e9-a1ea-79ca03012c0e | turn off the washroom lights | word_dur_outlier | -52.675 |
| aacc2480-45ea-11e9-b578-494a5b19ab8b | bring me the newspaper | word_dur_outlier | -52.674 |
| 226107f0-4469-11e9-beaa-1f3e1eab7bff | ok now switch the main language to english | word_dur_outlier | -52.67 |
| 12f85c20-44d5-11e9-a8b6-e96f2628bf65 | turn the temperature in the bedroom up | word_dur_outlier | -52.663 |
| 4e95ce90-446f-11e9-a9a5-5dbec3b8816a | set my phone's language to korean | word_dur_outlier | -52.659 |
| 60162a60-4501-11e9-a1ea-79ca03012c0e | turn on the washroom lights | word_dur_outlier | -52.655 |
| 60a47c40-45f4-11e9-aa19-e96346c3828f | decrease the heating in the bathroom | word_dur_outlier | -52.649 |
| 521df800-447c-11e9-a9a5-5dbec3b8816a | increase the sound volume | word_dur_outlier | -52.647 |
| ab17fdc0-45ee-11e9-aa19-e96346c3828f | get me the newspaper | word_dur_outlier | -52.644 |
| 32ff8c80-447d-11e9-a9a5-5dbec3b8816a | less heat | word_dur_outlier | -52.641 |
| b13a2b70-45d9-11e9-81ce-69b74fd7e64e | turn the heat down in the bathroom | word_dur_outlier | -52.638 |
| 92ca1860-4419-11e9-85a0-dd11eb2f13b6 | make it louder | word_dur_outlier | -52.631 |
| 86be44d0-44d5-11e9-a8b6-e96f2628bf65 | increase the temperature in the bathroom | word_dur_outlier | -52.628 |
| da5afba0-447c-11e9-a9a5-5dbec3b8816a | turn the heat up in the kitchen | word_dur_outlier | -52.623 |
| d8035fa0-45f3-11e9-aa19-e96346c3828f | turn up the heat in the bathroom | word_dur_outlier | -52.623 |
| 5730b970-44d3-11e9-a8b6-e96f2628bf65 | turn off the washroom lights | word_dur_outlier | -52.618 |
| 9cb75820-4512-11e9-9539-7f047cfe24d1 | allow a different language | word_dur_outlier | -52.604 |
| 927704c0-4529-11e9-a843-8db76f4b5e29 | turn up the heat in the washroom | word_dur_outlier | -52.595 |
| 221c8ad0-44eb-11e9-a1ea-79ca03012c0e | bring some juice | word_dur_outlier | -52.586 |
| 88a9c920-447d-11e9-a9a5-5dbec3b8816a | decrease the heating in the bedroom | word_dur_outlier | -52.575 |
| ee0097c0-4466-11e9-beaa-1f3e1eab7bff | turn down the heat | word_dur_outlier | -52.56 |
| 12a7c330-4469-11e9-beaa-1f3e1eab7bff | set my device to chinese | word_dur_outlier | -52.559 |
| f5152ce0-45df-11e9-81ce-69b74fd7e64e | bring me the newspaper | word_dur_outlier | -52.543 |
| bea79450-45ed-11e9-aa19-e96346c3828f | increase the heating in the kitchen | word_dur_outlier | -52.539 |
| 40f02ed0-45f4-11e9-aa19-e96346c3828f | turn the heat down in the washroom | word_dur_outlier | -52.53 |
| cc211fc0-44d0-11e9-a8b6-e96f2628bf65 | turn off the lights | word_dur_outlier | -52.526 |
| 91cd1c00-45e0-11e9-81ce-69b74fd7e64e | ok now switch the main language to chinese | word_dur_outlier | -52.51 |
| f7d5b380-44ce-11e9-a8b6-e96f2628bf65 | fetch the newspaper | word_dur_outlier | -52.507 |
| 18e2d830-44e5-11e9-bb82-bdba769643e7 | bring me some juice | word_dur_outlier | -52.503 |
| 53512850-4562-11e9-9600-8f19ade2128c | turn the heat down in the kitchen | word_dur_outlier | -52.503 |
| 6e8abf70-45d8-11e9-81ce-69b74fd7e64e | bring me the newspaper | word_dur_outlier | -52.5 |
| 8f6b7cd0-4505-11e9-a1ea-79ca03012c0e | turn down the heat in the bathroom | target_phones_at_floor | -52.495 |
| 6a17c310-4516-11e9-9035-7943ec3b842a | turn down the heat in the kitchen | word_dur_outlier | -52.494 |
| 7ce50980-4561-11e9-9600-8f19ade2128c | increase the heating in the kitchen | word_dur_outlier | -52.493 |
| a3482420-4513-11e9-9539-7f047cfe24d1 | turn the washroom lights on | word_dur_outlier | -52.478 |
| 48f23480-45e9-11e9-b578-494a5b19ab8b | set my device to chinese | word_dur_outlier | -52.473 |
| dc294b00-44d4-11e9-a8b6-e96f2628bf65 | increase the temperature in the kitchen | word_dur_outlier | -52.47 |
| 40685570-45d9-11e9-81ce-69b74fd7e64e | turn the washroom lights off | word_dur_outlier | -52.469 |
| bfd9b4f0-44eb-11e9-a1ea-79ca03012c0e | ok now switch the main language to korean | word_dur_outlier | -52.464 |
| d47fd9b0-44ec-11e9-a1ea-79ca03012c0e | turn the bedroom lights off | word_dur_outlier | -52.463 |
| 8a0efbf0-45d1-11e9-9992-dfba019cb646 | turn on the lights in the bedroom | target_phones_at_floor | -52.45 |
| cf4c03c0-45ea-11e9-b578-494a5b19ab8b | get me my socks | word_dur_outlier | -52.441 |
| 24de79d0-45c3-11e9-8ec0-7bf21d1cfe30 | turn the heat down in the kitchen | word_dur_outlier | -52.435 |
| 4c45d690-44dc-11e9-a8b6-e96f2628bf65 | increase the heating | word_dur_outlier | -52.43 |
| dbfc56b0-4518-11e9-9035-7943ec3b842a | turn the kitchen lights on | word_dur_outlier | -52.422 |
| 642e6fb0-45db-11e9-81ce-69b74fd7e64e | far too loud | word_dur_outlier | -52.419 |
| 461d0100-45d4-11e9-9992-dfba019cb646 | switch on the lights in the kitchen | word_dur_outlier | -52.408 |
| 5a933370-44d5-11e9-a8b6-e96f2628bf65 | increase the temperature in the washroom | word_dur_outlier | -52.406 |
| cc604ba0-44d0-11e9-a8b6-e96f2628bf65 | turn down the temperature in the bedroom | word_dur_outlier | -52.394 |
| 040c6ef0-44d4-11e9-a8b6-e96f2628bf65 | this video sound is too low turn up the volume | word_dur_outlier | -52.391 |
| 4c7e24f0-45ea-11e9-b578-494a5b19ab8b | turn off the lights in the bedroom | word_dur_outlier | -52.382 |
| 21d46ae0-4412-11e9-85a0-dd11eb2f13b6 | switch off the washroom lights | word_dur_outlier | -52.368 |
| 4d76f9f0-4594-11e9-9600-8f19ade2128c | switch off the lamp | word_dur_outlier | -52.365 |
| c8909a70-44da-11e9-a8b6-e96f2628bf65 | turn sound up | word_dur_outlier | -52.351 |
| 4de02090-45d7-11e9-81ce-69b74fd7e64e | turn up the heat in the washroom | word_dur_outlier | -52.344 |
| 8b8ec8c0-450e-11e9-9539-7f047cfe24d1 | turn up the heat | word_dur_outlier | -52.343 |
| 012790c0-44cf-11e9-a8b6-e96f2628bf65 | go get me some juice | word_dur_outlier | -52.341 |
| 20700c20-4513-11e9-9539-7f047cfe24d1 | make the music louder | word_dur_outlier | -52.334 |
| 3a421350-44e1-11e9-bb82-bdba769643e7 | could you decrease the heating | word_dur_outlier | -52.318 |
| f2440fd0-4450-11e9-beaa-1f3e1eab7bff | increase the heating in the bathroom | word_dur_outlier | -52.312 |
| 32fc2780-4535-11e9-b1e4-e5985dca719e | switch the language | word_dur_outlier | -52.304 |
| 79f21b10-446b-11e9-beaa-1f3e1eab7bff | turn up the heat in the washroom | word_dur_outlier | -52.3 |
| bf0b8310-45e9-11e9-b578-494a5b19ab8b | turn the temperature down | word_dur_outlier | -52.299 |
| 33a69ec0-4479-11e9-a9a5-5dbec3b8816a | increase the sound volume | word_dur_outlier | -52.281 |
| defdf8b0-45ee-11e9-aa19-e96346c3828f | go get me my socks | word_dur_outlier | -52.279 |
| c270d8b0-45ea-11e9-b578-494a5b19ab8b | get me some juice | word_dur_outlier | -52.261 |
| cb2930c0-4508-11e9-9539-7f047cfe24d1 | turn off the lamp | target_phones_at_floor | -52.257 |
| 0008cc10-4608-11e9-bc65-55b32b211b66 | turn up the washroom temperature | word_dur_outlier | -52.252 |
| 8ba7ff60-45b9-11e9-8ec0-7bf21d1cfe30 | turn the bedroom heat up | word_dur_outlier | -52.251 |
| 9cab6bb0-44da-11e9-a8b6-e96f2628bf65 | turn off the washroom lights | word_dur_outlier | -52.251 |
| ecb485c0-44d4-11e9-a8b6-e96f2628bf65 | turn up the heat in the kitchen | word_dur_outlier | -52.236 |
| ef510520-452d-11e9-b1e4-e5985dca719e | turn up the bathroom temperature | word_dur_outlier | -52.234 |
| 489c9a70-45e9-11e9-b578-494a5b19ab8b | turn the lights off in the kitchen | word_dur_outlier | -52.228 |
| 7f9c2b60-447e-11e9-a9a5-5dbec3b8816a | i need to practice my german switch the language | word_dur_outlier | -52.227 |
| 0a0719f0-45dc-11e9-81ce-69b74fd7e64e | turn up the heat in the bathroom | word_dur_outlier | -52.223 |
| 2271c930-450b-11e9-9539-7f047cfe24d1 | turn the lamp on | word_dur_outlier | -52.219 |
| a24b9cd0-45f1-11e9-aa19-e96346c3828f | turn the temperature up in the washroom | word_dur_outlier | -52.214 |
| 11b4b6f0-4535-11e9-b1e4-e5985dca719e | bring shoes | word_dur_outlier | -52.213 |
| 4ace2030-4417-11e9-85a0-dd11eb2f13b6 | turn up the heat | word_dur_outlier | -52.198 |
| 97393c00-450e-11e9-9539-7f047cfe24d1 | turn the heat up in the kitchen | word_dur_outlier | -52.194 |
| 9c0dcf60-441a-11e9-85a0-dd11eb2f13b6 | less heat | word_dur_outlier | -52.179 |
| 64278ad0-447b-11e9-a9a5-5dbec3b8816a | make the music softer | word_dur_outlier | -52.173 |
| 1eaf86b0-452f-11e9-b1e4-e5985dca719e | i need to practice my english switch the language | word_dur_outlier | -52.167 |
| b5f5d2e0-44d5-11e9-a8b6-e96f2628bf65 | could you decrease the heating please | word_dur_outlier | -52.165 |
| 573d37d0-446b-11e9-beaa-1f3e1eab7bff | increase the temperature in the kitchen | word_dur_outlier | -52.158 |
| 729f0510-455d-11e9-aa52-bf2189a03a60 | change the language | word_dur_outlier | -52.158 |
| 375bfbd0-450c-11e9-9539-7f047cfe24d1 | turn on the bathroom lights | word_dur_outlier | -52.145 |
| 5dd288f0-4472-11e9-a9a5-5dbec3b8816a | increase the heating in the bathroom | word_dur_outlier | -52.143 |
| 4fc84360-44d8-11e9-a8b6-e96f2628bf65 | turn off the lights | word_dur_outlier | -52.127 |
| a5f778b0-45ef-11e9-aa19-e96346c3828f | bring me the newspaper | word_dur_outlier | -52.117 |
| 751b6310-44d6-11e9-a8b6-e96f2628bf65 | decrease the temperature in the bathroom | word_dur_outlier | -52.115 |
| 3ed44370-44d2-11e9-a8b6-e96f2628bf65 | switch on the kitchen lights | word_dur_outlier | -52.104 |
| 8321e270-444c-11e9-beaa-1f3e1eab7bff | turn down the temperature in the kitchen | word_dur_outlier | -52.102 |
| 4492e1c0-45d8-11e9-81ce-69b74fd7e64e | turn the temperature down in the bathroom | word_dur_outlier | -52.098 |
| 4078b090-4512-11e9-9539-7f047cfe24d1 | bring me some juice | word_dur_outlier | -52.098 |
| a404f560-451c-11e9-9035-7943ec3b842a | go get me my shoes | word_dur_outlier | -52.072 |
| 1da52060-44d3-11e9-a8b6-e96f2628bf65 | turn down the heat in the washroom | word_dur_outlier | -52.067 |
| 56e8afc0-44da-11e9-a8b6-e96f2628bf65 | switch the lights off in the kitchen | word_dur_outlier | -52.062 |
| ab16c1c0-44dc-11e9-a8b6-e96f2628bf65 | turn up the heat in the kitchen | word_dur_outlier | -52.052 |
| 70039650-4534-11e9-b1e4-e5985dca719e | bring newspaper | word_dur_outlier | -52.051 |
| 8518b320-447d-11e9-a9a5-5dbec3b8816a | decrease the temperature in the bedroom | word_dur_outlier | -52.048 |
| d8c93090-4607-11e9-bc65-55b32b211b66 | turn up the temperature in the kitchen | word_dur_outlier | -52.04 |
| 13589d30-44d8-11e9-a8b6-e96f2628bf65 | i need to practice my chinese switch the language | word_dur_outlier | -52.04 |
| c8b8b310-4562-11e9-9600-8f19ade2128c | turn the temperature down in the bathroom | word_dur_outlier | -52.017 |
| 5fe6a750-45f0-11e9-aa19-e96346c3828f | turn off the music | word_dur_outlier | -52.005 |
| 04e3ce10-44d2-11e9-a8b6-e96f2628bf65 | switch on the lamp | word_dur_outlier | -52.005 |
| 2275d810-45e0-11e9-81ce-69b74fd7e64e | bring me my socks | word_dur_outlier | -52.0 |
| 7250ec00-45d4-11e9-9992-dfba019cb646 | lights on in the bedroom | word_dur_outlier | -51.993 |
| 20196b60-4539-11e9-b1e4-e5985dca719e | this video sound is too low turn up the volume | word_dur_outlier | -51.99 |
| e9d5d730-44d1-11e9-a8b6-e96f2628bf65 | put on the music | word_dur_outlier | -51.988 |
| b52a5440-44cf-11e9-a8b6-e96f2628bf65 | lights on in the kitchen | word_dur_outlier | -51.986 |
| 4c8e0250-450c-11e9-9539-7f047cfe24d1 | turn on the lamp | word_dur_outlier | -51.986 |
| b1dcd790-447a-11e9-a9a5-5dbec3b8816a | go get me my socks | word_dur_outlier | -51.985 |
| 31c31f40-4459-11e9-beaa-1f3e1eab7bff | ok now switch the main language to chinese | word_dur_outlier | -51.983 |
| 13b02a50-449c-11e9-a9a5-5dbec3b8816a | turn the lights on | word_dur_outlier | -51.979 |
| b705dd90-4478-11e9-a9a5-5dbec3b8816a | switch the kitchen lights on | word_dur_outlier | -51.971 |
| 1a9bafe0-45a2-11e9-bf4b-216bfa333ac2 | switch the language | word_dur_outlier | -51.951 |
| 71a7e300-44dd-11e9-a8b6-e96f2628bf65 | increase the heating in the washroom | word_dur_outlier | -51.951 |
| a22d9f20-44e1-11e9-bb82-bdba769643e7 | set my phone's language to english | word_dur_outlier | -51.951 |
| 363a3b80-4535-11e9-b1e4-e5985dca719e | switch language | word_dur_outlier | -51.933 |
| f267ef00-4562-11e9-9600-8f19ade2128c | bring me the newspaper | word_dur_outlier | -51.924 |
| 7dd7b710-44d6-11e9-a8b6-e96f2628bf65 | decrease the heating in the bathroom | word_dur_outlier | -51.911 |
| d01c2d10-44ce-11e9-a8b6-e96f2628bf65 | decrease the temperature in the washroom | word_dur_outlier | -51.908 |
| 66324a60-4438-11e9-beaa-1f3e1eab7bff | bring me my shoes | target_phones_at_floor | -51.904 |
| b562cc90-44d3-11e9-a8b6-e96f2628bf65 | increase the sound | word_dur_outlier | -51.9 |
| 1e97dd70-44d6-11e9-a8b6-e96f2628bf65 | decrease the heating in the bedroom | word_dur_outlier | -51.89 |
| 491194a0-45ef-11e9-aa19-e96346c3828f | less heat | word_dur_outlier | -51.876 |
| 183f6450-4479-11e9-a9a5-5dbec3b8816a | switch off the washroom lights | word_dur_outlier | -51.874 |
| c72c5f90-45d7-11e9-81ce-69b74fd7e64e | turn down the heat in the kitchen | word_dur_outlier | -51.859 |
| 4bd273f0-44df-11e9-a8b6-e96f2628bf65 | bring me my socks | word_dur_outlier | -51.855 |
| c4564840-45ef-11e9-aa19-e96346c3828f | bring my socks | word_dur_outlier | -51.848 |
| ab180900-44d6-11e9-a8b6-e96f2628bf65 | lower the volume | word_dur_outlier | -51.844 |
| bd917210-447c-11e9-a9a5-5dbec3b8816a | could you increase the heating please | word_dur_outlier | -51.839 |
| 8b048960-447a-11e9-a9a5-5dbec3b8816a | get me the newspaper | word_dur_outlier | -51.836 |
| 5e92e5e0-45ea-11e9-b578-494a5b19ab8b | turn the temperature in the bedroom down | word_dur_outlier | -51.831 |
| 13295120-45db-11e9-81ce-69b74fd7e64e | turn the sound up | word_dur_outlier | -51.828 |
| ea88ea10-444e-11e9-beaa-1f3e1eab7bff | lights on in the washroom | word_dur_outlier | -51.827 |
| 0c54d2d0-44d1-11e9-a8b6-e96f2628bf65 | get me some juice | word_dur_outlier | -51.818 |
| 00f33440-45d5-11e9-9992-dfba019cb646 | turn sound up | word_dur_outlier | -51.805 |
| 0bdef070-44da-11e9-a8b6-e96f2628bf65 | turn on the bathroom lights | word_dur_outlier | -51.799 |
| 11576ef0-45e9-11e9-b578-494a5b19ab8b | turn the kitchen lights on | word_dur_outlier | -51.795 |
| e9018140-45c3-11e9-8ec0-7bf21d1cfe30 | turn down the heat in the washroom | word_dur_outlier | -51.795 |
| 4f6d4e50-4529-11e9-a843-8db76f4b5e29 | ok now switch the main language to german | word_dur_outlier | -51.777 |
| 28e7dd10-4513-11e9-9539-7f047cfe24d1 | make the music softer | word_dur_outlier | -51.769 |
| d06da910-4479-11e9-a9a5-5dbec3b8816a | increase the temperature in the bedroom | word_dur_outlier | -51.757 |
| beae42f0-455c-11e9-aa52-bf2189a03a60 | turn down the bathroom temperature | word_dur_outlier | -51.755 |
| 6f7f2d10-44d1-11e9-a8b6-e96f2628bf65 | switch off the lights in the kitchen | word_dur_outlier | -51.754 |
| 61a9f0f0-44d9-11e9-a8b6-e96f2628bf65 | increase the heating in the kitchen | word_dur_outlier | -51.733 |
| 08b7bc10-4467-11e9-beaa-1f3e1eab7bff | turn off the lamp | word_dur_outlier | -51.725 |
| 6d4ec640-44d6-11e9-a8b6-e96f2628bf65 | turn the heat down in the bathroom | word_dur_outlier | -51.723 |
| 8e0e1080-44d5-11e9-a8b6-e96f2628bf65 | increase the heating in the bathroom | word_dur_outlier | -51.717 |
| cb9cb200-45d7-11e9-81ce-69b74fd7e64e | turn the heat down in the kitchen | word_dur_outlier | -51.71 |
| b1f64a10-4419-11e9-85a0-dd11eb2f13b6 | that's too quiet | word_dur_outlier | -51.685 |
| 9ecdbb00-44d0-11e9-a8b6-e96f2628bf65 | turn up the bathroom temperature | word_dur_outlier | -51.678 |
| 8c5193f0-4608-11e9-bc65-55b32b211b66 | turn up the heat in the bathroom | word_dur_outlier | -51.677 |
| 0b0a5f40-4412-11e9-85a0-dd11eb2f13b6 | lights off in the kitchen | word_dur_outlier | -51.668 |
| e2c83d90-45e2-11e9-81ce-69b74fd7e64e | switch off the lights | word_dur_outlier | -51.666 |
| 09d6b810-4450-11e9-beaa-1f3e1eab7bff | turn up the temperature in the kitchen | word_dur_outlier | -51.665 |
| 3b62b760-4556-11e9-aa52-bf2189a03a60 | turn up the temperature in the bedroom | word_dur_outlier | -51.661 |
| dcae1b50-44e8-11e9-a1ea-79ca03012c0e | switch on the lights in the bedroom | word_dur_outlier | -51.653 |
| d12338a0-44d5-11e9-a8b6-e96f2628bf65 | turn down the heat in the kitchen | word_dur_outlier | -51.648 |
| 3e5fa9a0-45d8-11e9-81ce-69b74fd7e64e | turn down the bathroom temperature | word_dur_outlier | -51.62 |
| 285b2f40-44d8-11e9-a8b6-e96f2628bf65 | i need to practice my korean switch the language | word_dur_outlier | -51.616 |
| 119bed10-455c-11e9-aa52-bf2189a03a60 | turn down the temperature in the bedroom | word_dur_outlier | -51.614 |
| 9be2a2d0-44ed-11e9-a1ea-79ca03012c0e | turn up the temperature in the bedroom | word_dur_outlier | -51.609 |
| 4bf187f0-44cf-11e9-a8b6-e96f2628bf65 | set my phone's language to english | word_dur_outlier | -51.607 |
| dec0e3f0-45d3-11e9-9992-dfba019cb646 | turn down the temperature | word_dur_outlier | -51.593 |
| 7be0d720-45e9-11e9-b578-494a5b19ab8b | turn the temperature up in the bathroom | word_dur_outlier | -51.592 |
| 7a791830-44d5-11e9-a8b6-e96f2628bf65 | turn the heat up in the bathroom | word_dur_outlier | -51.589 |
| 11624e00-4531-11e9-b1e4-e5985dca719e | turn the lights on | word_dur_outlier | -51.588 |
| 0fa7f040-44e3-11e9-bb82-bdba769643e7 | turn on the kitchen lights | word_dur_outlier | -51.585 |
| b54aa390-4479-11e9-a9a5-5dbec3b8816a | turn up the heat in the kitchen | word_dur_outlier | -51.584 |
| 150c8770-4417-11e9-85a0-dd11eb2f13b6 | switch off the lights | word_dur_outlier | -51.582 |
| a1883bb0-45c3-11e9-8ec0-7bf21d1cfe30 | go get me my socks | word_dur_outlier | -51.57 |
| 5227c980-4520-11e9-a843-8db76f4b5e29 | i need to hear this increase the volume | word_dur_outlier | -51.56 |
| e84435e0-452d-11e9-b1e4-e5985dca719e | increase the temperature in the washroom | word_dur_outlier | -51.554 |
| e8a341a0-4534-11e9-b1e4-e5985dca719e | bring juice | word_dur_outlier | -51.551 |
| c82b5fb0-447c-11e9-a9a5-5dbec3b8816a | turn up the temperature in the kitchen | word_dur_outlier | -51.539 |
| 2db77a50-4412-11e9-85a0-dd11eb2f13b6 | turn it up | word_dur_outlier | -51.539 |
| 452ab110-447c-11e9-a9a5-5dbec3b8816a | make it louder | word_dur_outlier | -51.534 |
| 176e25c0-45e6-11e9-b578-494a5b19ab8b | turn up the bedroom heat | word_dur_outlier | -51.528 |
| 04e25a90-44ea-11e9-a1ea-79ca03012c0e | turn up the heat in the kitchen | word_dur_outlier | -51.524 |
| 7017e0b0-447b-11e9-a9a5-5dbec3b8816a | turn the heat up | word_dur_outlier | -51.516 |
| 00b14a20-44e1-11e9-bb82-bdba769643e7 | ok now switch the main language to german | word_dur_outlier | -51.5 |
| b6fc97b0-44d9-11e9-a8b6-e96f2628bf65 | switch the bedroom lights on | word_dur_outlier | -51.497 |
| 30103d10-4533-11e9-b1e4-e5985dca719e | turn the kitchen temperature up | word_dur_outlier | -51.494 |
| c64cee30-44e9-11e9-a1ea-79ca03012c0e | decrease the volume | word_dur_outlier | -51.48 |
| c3c40e80-44eb-11e9-a1ea-79ca03012c0e | ok now switch the main language to english | word_dur_outlier | -51.476 |
| bc42ad80-44d5-11e9-a8b6-e96f2628bf65 | turn down the temperature in the kitchen | word_dur_outlier | -51.473 |
| 6f5896a0-44ef-11e9-a1ea-79ca03012c0e | ok now switch the main language to english | word_dur_outlier | -51.458 |
| f6d99650-4478-11e9-a9a5-5dbec3b8816a | switch off the lights in the kitchen | word_dur_outlier | -51.457 |
| 51beeaf0-45e3-11e9-81ce-69b74fd7e64e | turn the temperature in the bedroom up | word_dur_outlier | -51.447 |
| aa905970-4539-11e9-b1e4-e5985dca719e | increase the temperature in the bedroom | word_dur_outlier | -51.443 |
| 93d97150-45e1-11e9-81ce-69b74fd7e64e | lights on in the kitchen | word_dur_outlier | -51.433 |
| cb6bf830-44de-11e9-a8b6-e96f2628bf65 | lamp off | word_dur_outlier | -51.426 |
| f86defa0-45f1-11e9-aa19-e96346c3828f | decrease the temperature in the bedroom | word_dur_outlier | -51.422 |
| c6624f90-4468-11e9-beaa-1f3e1eab7bff | bring me some juice | word_dur_outlier | -51.414 |
| b63bb2f0-447c-11e9-a9a5-5dbec3b8816a | increase the heating | word_dur_outlier | -51.409 |
| aed94920-45ba-11e9-8ec0-7bf21d1cfe30 | set my phone's language to chinese | word_dur_outlier | -51.408 |
| 0d4890b0-45d9-11e9-81ce-69b74fd7e64e | ok now switch the main language to english | word_dur_outlier | -51.39 |
| 55c073f0-444c-11e9-beaa-1f3e1eab7bff | turn the heat up in the washroom | word_dur_outlier | -51.386 |
| 988b1730-449c-11e9-a9a5-5dbec3b8816a | turn the lights on in the kitchen | word_dur_outlier | -51.376 |
| 5a63e450-444c-11e9-beaa-1f3e1eab7bff | increase the temperature in the washroom | word_dur_outlier | -51.368 |
| c9632d00-45e8-11e9-b578-494a5b19ab8b | turn down the temperature | word_dur_outlier | -51.365 |
| 6495c640-44d9-11e9-a8b6-e96f2628bf65 | turn on the kitchen lights | word_dur_outlier | -51.353 |
| c7884700-452e-11e9-b1e4-e5985dca719e | allow a different language | word_dur_outlier | -51.34 |
| d6f17230-4479-11e9-a9a5-5dbec3b8816a | turn up the washroom temperature | word_dur_outlier | -51.335 |
| bc7b6ab0-45db-11e9-81ce-69b74fd7e64e | turn up the temperature in the bedroom | word_dur_outlier | -51.333 |
| 6fe44a10-45da-11e9-81ce-69b74fd7e64e | lights on in the bathroom | word_dur_outlier | -51.328 |
| 014f21b0-44ea-11e9-a1ea-79ca03012c0e | increase the heating in the kitchen | word_dur_outlier | -51.314 |
| 8a30a430-4612-11e9-bc65-55b32b211b66 | turn the lights on in the kitchen | word_dur_outlier | -51.314 |
| 2485d400-447a-11e9-a9a5-5dbec3b8816a | turn the heat down in the kitchen | word_dur_outlier | -51.299 |
| 94e60190-452c-11e9-b1e4-e5985dca719e | turn the temperature in the bedroom down | word_dur_outlier | -51.297 |
| b3128530-45ea-11e9-b578-494a5b19ab8b | turn volume down | word_dur_outlier | -51.29 |
| 1b284240-450f-11e9-9539-7f047cfe24d1 | turn volume down | word_dur_outlier | -51.288 |
| def24ad0-45ec-11e9-aa19-e96346c3828f | switch on the washroom lights | word_dur_outlier | -51.239 |
| 108096b0-4417-11e9-85a0-dd11eb2f13b6 | switch on the lights | word_dur_outlier | -51.234 |
| 181afaf0-444e-11e9-beaa-1f3e1eab7bff | ok now switch the main language to english | word_dur_outlier | -51.231 |
| 0673d8b0-45ea-11e9-b578-494a5b19ab8b | turn the kitchen lights on | word_dur_outlier | -51.211 |
| 5c5df160-45d2-11e9-9992-dfba019cb646 | turn the temperature in the bedroom up | word_dur_outlier | -51.206 |
| e3ee46b0-44d4-11e9-a8b6-e96f2628bf65 | increase the heating in the kitchen | word_dur_outlier | -51.204 |
| 2af33860-460e-11e9-bc65-55b32b211b66 | turn up the bathroom temperature | word_dur_outlier | -51.191 |
| 9e98f290-44d4-11e9-a8b6-e96f2628bf65 | increase the heating | word_dur_outlier | -51.186 |
| fd98cd70-450a-11e9-9539-7f047cfe24d1 | turn down the heat | word_dur_outlier | -51.186 |
| ed098e20-44d5-11e9-a8b6-e96f2628bf65 | decrease the heating in the kitchen | word_dur_outlier | -51.185 |
| d7688310-44de-11e9-a8b6-e96f2628bf65 | decrease the heating in the bathroom | word_dur_outlier | -51.179 |
| 3f7b00d0-447c-11e9-a9a5-5dbec3b8816a | turn sound up | word_dur_outlier | -51.17 |
| 4fec70b0-45ea-11e9-b578-494a5b19ab8b | turn the bedroom lights off | word_dur_outlier | -51.17 |
| 8e0d4d70-4436-11e9-beaa-1f3e1eab7bff | turn up the bedroom heat | target_phones_at_floor | -51.168 |
| 1da8c750-447a-11e9-a9a5-5dbec3b8816a | turn the kitchen temperature down | word_dur_outlier | -51.166 |
| 9c5a05c0-45ea-11e9-b578-494a5b19ab8b | turn the sound up | word_dur_outlier | -51.146 |
| 54c593b0-45c1-11e9-8ec0-7bf21d1cfe30 | it's too loud turn the volume down | word_dur_outlier | -51.142 |
| d67faab0-44d3-11e9-a8b6-e96f2628bf65 | far too quiet | word_dur_outlier | -51.142 |
| 32bab350-44d5-11e9-a8b6-e96f2628bf65 | increase the heating in the bedroom | word_dur_outlier | -51.14 |
| bff12070-44de-11e9-a8b6-e96f2628bf65 | turn down the heat in the bathroom | word_dur_outlier | -51.134 |
| 04b1c2e0-45d5-11e9-9992-dfba019cb646 | turn it up | word_dur_outlier | -51.134 |
| 42b99ee0-451d-11e9-9035-7943ec3b842a | i need to practice my korean switch the language | word_dur_outlier | -51.133 |
| b016d380-444c-11e9-beaa-1f3e1eab7bff | decrease the temperature in the bedroom | word_dur_outlier | -51.132 |
| 1cc63df0-45d7-11e9-81ce-69b74fd7e64e | increase the heating in the bedroom | word_dur_outlier | -51.132 |
| f9d6b2a0-44d9-11e9-a8b6-e96f2628bf65 | lights on in the washroom | word_dur_outlier | -51.13 |
| 67b45540-44e2-11e9-bb82-bdba769643e7 | i need to practice my chinese switch the language | word_dur_outlier | -51.125 |
| e2135ed0-4519-11e9-9035-7943ec3b842a | more heat | word_dur_outlier | -51.111 |
| 7a139660-45d7-11e9-81ce-69b74fd7e64e | turn up the heat in the bathroom | word_dur_outlier | -51.105 |
| a25939f0-4608-11e9-bc65-55b32b211b66 | could you decrease the heating | word_dur_outlier | -51.097 |
| 404cb630-4520-11e9-a843-8db76f4b5e29 | i can't hear that | word_dur_outlier | -51.079 |
| baebc9b0-44cd-11e9-a8b6-e96f2628bf65 | turn the bedroom lights on | word_dur_outlier | -51.072 |
| b2268320-451c-11e9-9035-7943ec3b842a | use a different language | word_dur_outlier | -51.065 |
| 636bd120-4519-11e9-9035-7943ec3b842a | increase the volume | word_dur_outlier | -51.063 |
| bb62dc80-45e0-11e9-81ce-69b74fd7e64e | set my phone's language to chinese | target_phones_at_floor | -51.06 |
| cd2580b0-452e-11e9-b1e4-e5985dca719e | change the language | word_dur_outlier | -51.059 |
| 3f2d0890-45d4-11e9-9992-dfba019cb646 | turn the lights on in the kitchen | word_dur_outlier | -51.046 |
| f0ff95e0-45e5-11e9-b578-494a5b19ab8b | turn on the lamp | word_dur_outlier | -51.044 |
| 24394e70-45ea-11e9-b578-494a5b19ab8b | turn the temperature up in the bathroom | word_dur_outlier | -51.01 |
| 06edc450-44d1-11e9-a8b6-e96f2628bf65 | go get the newspaper | word_dur_outlier | -51.01 |
| bdc5b2c0-44cf-11e9-a8b6-e96f2628bf65 | turn on the lights in the bedroom | word_dur_outlier | -51.008 |
| b98dfaf0-446b-11e9-beaa-1f3e1eab7bff | turn down the temperature in the bedroom | word_dur_outlier | -50.995 |
| 47980fb0-450d-11e9-9539-7f047cfe24d1 | i need volume | word_dur_outlier | -50.992 |
| ae5e49c0-45db-11e9-81ce-69b74fd7e64e | turn up the heat in the kitchen | word_dur_outlier | -50.99 |
| 5b34fdb0-4451-11e9-beaa-1f3e1eab7bff | turn down the heat in the washroom | word_dur_outlier | -50.989 |
| c802b2b0-4524-11e9-a843-8db76f4b5e29 | switch on the lights in the bedroom | word_dur_outlier | -50.978 |
| d8bd5520-4514-11e9-9035-7943ec3b842a | bring me my socks | word_dur_outlier | -50.976 |
| 4dc74aa0-44d5-11e9-a8b6-e96f2628bf65 | turn the heat up in the washroom | word_dur_outlier | -50.967 |
| 0fd56420-447b-11e9-a9a5-5dbec3b8816a | set my phone's language to english | word_dur_outlier | -50.962 |
| 7953f690-447c-11e9-a9a5-5dbec3b8816a | turn sound down | word_dur_outlier | -50.961 |
| 20799e80-4512-11e9-9539-7f047cfe24d1 | bring me the newspaper | word_dur_outlier | -50.958 |
| 2fb15dd0-447b-11e9-a9a5-5dbec3b8816a | turn the washroom lights off | word_dur_outlier | -50.948 |
| e0d54cb0-446d-11e9-beaa-1f3e1eab7bff | turn the heat down in the kitchen | word_dur_outlier | -50.94 |
| f7c74a50-447b-11e9-a9a5-5dbec3b8816a | turn the bathroom lights on | word_dur_outlier | -50.939 |
| d3dcd7d0-447c-11e9-a9a5-5dbec3b8816a | increase the heating in the kitchen | word_dur_outlier | -50.932 |
| 2e168560-4532-11e9-b1e4-e5985dca719e | kitchen lights off | word_dur_outlier | -50.928 |
| d3d2f420-4479-11e9-a9a5-5dbec3b8816a | increase the heating in the bedroom | word_dur_outlier | -50.922 |
| 62581000-4541-11e9-b1e4-e5985dca719e | turn the washroom lights on | word_dur_outlier | -50.901 |
| 6f01e090-44ee-11e9-a1ea-79ca03012c0e | turn the temperature down in the bathroom | word_dur_outlier | -50.899 |
| 671d9740-4555-11e9-aa52-bf2189a03a60 | increase the sound volume | word_dur_outlier | -50.894 |
| 320117e0-45f4-11e9-aa19-e96346c3828f | decrease the heating in the bedroom | word_dur_outlier | -50.891 |
| 4e018120-455c-11e9-aa52-bf2189a03a60 | decrease the heating in the washroom | word_dur_outlier | -50.879 |
| 79317f80-45f2-11e9-aa19-e96346c3828f | set language to chinese | word_dur_outlier | -50.873 |
| d01f7b10-4513-11e9-9539-7f047cfe24d1 | turn the lights off in the kitchen | word_dur_outlier | -50.868 |
| 1811b6e0-4474-11e9-a9a5-5dbec3b8816a | switch on the lights | word_dur_outlier | -50.865 |
| 21aa0a00-44d7-11e9-a8b6-e96f2628bf65 | bring shoes | word_dur_outlier | -50.862 |
| 7db40340-44a6-11e9-a9a5-5dbec3b8816a | turn up the bathroom temperature | word_dur_outlier | -50.845 |
| ec1fbdd0-44ea-11e9-a1ea-79ca03012c0e | turn the heat down in the bathroom | word_dur_outlier | -50.844 |
| bc087b80-4555-11e9-aa52-bf2189a03a60 | turn it down | word_dur_outlier | -50.844 |
| 94d4ddc0-45e0-11e9-81ce-69b74fd7e64e | switch languages | word_dur_outlier | -50.835 |
| db510650-447a-11e9-a9a5-5dbec3b8816a | set the language | word_dur_outlier | -50.827 |
| b9533000-45d8-11e9-81ce-69b74fd7e64e | go get me my shoes | word_dur_outlier | -50.825 |
| d471bd20-45e2-11e9-81ce-69b74fd7e64e | switch on the lights | word_dur_outlier | -50.797 |
| 01071990-4555-11e9-aa52-bf2189a03a60 | switch the lights off | word_dur_outlier | -50.785 |
| 5f3ccb80-446b-11e9-beaa-1f3e1eab7bff | turn the heat up in the kitchen | word_dur_outlier | -50.774 |
| 00412bf0-451d-11e9-9035-7943ec3b842a | ok now switch the main language to chinese | word_dur_outlier | -50.764 |
| f4944750-44d2-11e9-a8b6-e96f2628bf65 | turn off the kitchen lights | word_dur_outlier | -50.764 |
| e74d9c70-45d3-11e9-9992-dfba019cb646 | turn down the heat | word_dur_outlier | -50.758 |
| 2b5858c0-44cf-11e9-a8b6-e96f2628bf65 | set the language | word_dur_outlier | -50.755 |
| 0ce01d40-455d-11e9-aa52-bf2189a03a60 | get me the newspaper | word_dur_outlier | -50.743 |
| 8ea127e0-45c9-11e9-8ec0-7bf21d1cfe30 | change the language | word_dur_outlier | -50.73 |
| 23eeca00-45c0-11e9-8ec0-7bf21d1cfe30 | turn down the volume | target_phones_at_floor | -50.724 |
| 1a7b38a0-447b-11e9-a9a5-5dbec3b8816a | i need to practice my german switch the language | word_dur_outlier | -50.715 |
| 62ce4e00-45dc-11e9-81ce-69b74fd7e64e | turn the temperature in the bedroom down | word_dur_outlier | -50.682 |
| b55dcfd0-455d-11e9-aa52-bf2189a03a60 | ok now switch the main language to chinese | word_dur_outlier | -50.676 |
| 5adc7e60-450a-11e9-9539-7f047cfe24d1 | turn down the temperature in the bedroom | word_dur_outlier | -50.672 |
| abbf9070-44d2-11e9-a8b6-e96f2628bf65 | turn the washroom lights on | word_dur_outlier | -50.667 |
| 12dbdf60-4515-11e9-9035-7943ec3b842a | ok now switch the main language to chinese | word_dur_outlier | -50.664 |
| 27a10b30-44d1-11e9-a8b6-e96f2628bf65 | allow a different language | word_dur_outlier | -50.658 |
| 135bb450-45f2-11e9-aa19-e96346c3828f | turn down the heat in the bathroom | word_dur_outlier | -50.655 |
| 4340a640-447a-11e9-a9a5-5dbec3b8816a | decrease the temperature in the bedroom | word_dur_outlier | -50.634 |
| 049065f0-45da-11e9-81ce-69b74fd7e64e | switch on the lights in the kitchen | word_dur_outlier | -50.621 |
| dc7bf780-44d7-11e9-a8b6-e96f2628bf65 | ok now switch the main language to english | word_dur_outlier | -50.618 |
| 45e24b30-44d2-11e9-a8b6-e96f2628bf65 | turn the lights on in the kitchen | word_dur_outlier | -50.615 |
| afe3d350-4612-11e9-bc65-55b32b211b66 | turn on the washroom lights | word_dur_outlier | -50.608 |
| 17594ba0-44dd-11e9-a8b6-e96f2628bf65 | increase the heating in the bedroom | word_dur_outlier | -50.596 |
| a4dbdf90-447b-11e9-a9a5-5dbec3b8816a | turn on the kitchen lights | word_dur_outlier | -50.576 |
| 4c49c0d0-4521-11e9-a843-8db76f4b5e29 | turn down the heat in the washroom | word_dur_outlier | -50.575 |
| db94fdc0-45e6-11e9-b578-494a5b19ab8b | turn the temperature in the bedroom down | word_dur_outlier | -50.562 |
| 5e666d70-44d3-11e9-a8b6-e96f2628bf65 | switch off the washroom lights | word_dur_outlier | -50.56 |
| 5d319460-447a-11e9-a9a5-5dbec3b8816a | decrease the heating in the washroom | word_dur_outlier | -50.558 |
| 8b74ed30-45d4-11e9-9992-dfba019cb646 | lights on in the washroom | word_dur_outlier | -50.552 |
| 81bfc840-453a-11e9-b1e4-e5985dca719e | bring newspaper | word_dur_outlier | -50.548 |
| 9de9cfa0-444c-11e9-beaa-1f3e1eab7bff | turn down the temperature in the bedroom | word_dur_outlier | -50.541 |
| b833a270-4468-11e9-beaa-1f3e1eab7bff | bring me the newspaper | word_dur_outlier | -50.531 |
| fe50b770-45e9-11e9-b578-494a5b19ab8b | lights on in the kitchen | word_dur_outlier | -50.524 |
| 5572c640-4556-11e9-aa52-bf2189a03a60 | increase the temperature in the bedroom | word_dur_outlier | -50.519 |
| 6465d040-4513-11e9-9539-7f047cfe24d1 | turn the lamp off | word_dur_outlier | -50.513 |
| 3f5b7520-45e0-11e9-81ce-69b74fd7e64e | turn the heat down in the bathroom | word_dur_outlier | -50.511 |
| 101a1c30-44a5-11e9-a9a5-5dbec3b8816a | switch the lights on | word_dur_outlier | -50.507 |
| a6d6c7c0-44d4-11e9-a8b6-e96f2628bf65 | could you increase the heating | word_dur_outlier | -50.507 |
| 74153b20-447d-11e9-a9a5-5dbec3b8816a | turn down the temperature in the bedroom | word_dur_outlier | -50.505 |
| 526745c0-446b-11e9-beaa-1f3e1eab7bff | turn up the temperature in the kitchen | word_dur_outlier | -50.502 |
| ec725260-4531-11e9-b1e4-e5985dca719e | turn on the washroom lights | word_dur_outlier | -50.496 |
| b8a1add0-4529-11e9-a843-8db76f4b5e29 | turn the heat up in the bathroom | word_dur_outlier | -50.494 |
| 4ea46ec0-44d6-11e9-a8b6-e96f2628bf65 | decrease the heating in the washroom | word_dur_outlier | -50.493 |
| 30e8fe00-447c-11e9-a9a5-5dbec3b8816a | switch off the washroom lights | word_dur_outlier | -50.489 |
| cd445aa0-45ef-11e9-aa19-e96346c3828f | get me my shoes | word_dur_outlier | -50.47 |
| eeddcb30-44d0-11e9-a8b6-e96f2628bf65 | change language | word_dur_outlier | -50.456 |
| 96240900-44ee-11e9-a1ea-79ca03012c0e | get me the newspaper | word_dur_outlier | -50.445 |
| 72be5b10-44e8-11e9-a1ea-79ca03012c0e | turn up the temperature | word_dur_outlier | -50.435 |
| bdb76d70-4478-11e9-a9a5-5dbec3b8816a | turn on the lights in the bedroom | word_dur_outlier | -50.433 |
| e7325a00-45d8-11e9-81ce-69b74fd7e64e | set language to chinese | word_dur_outlier | -50.431 |
| a1894f30-44e9-11e9-a1ea-79ca03012c0e | i couldn't hear anything turn up the volume | word_dur_outlier | -50.412 |
| f13a75f0-447a-11e9-a9a5-5dbec3b8816a | ok now switch the main language to chinese | word_dur_outlier | -50.404 |
| e748d4f0-45e8-11e9-b578-494a5b19ab8b | switch on the lamp | word_dur_outlier | -50.402 |
| f02af690-44ce-11e9-a8b6-e96f2628bf65 | get me the newspaper | word_dur_outlier | -50.401 |
| 620ea030-451b-11e9-9035-7943ec3b842a | bring me my socks | word_dur_outlier | -50.397 |
| ec7a6110-45d3-11e9-9992-dfba019cb646 | turn the heat down | word_dur_outlier | -50.386 |
| 3ac44450-45e1-11e9-81ce-69b74fd7e64e | turn off the lamp | word_dur_outlier | -50.38 |
| 63a2d8c0-44ef-11e9-a1ea-79ca03012c0e | ok now switch the main language to chinese | word_dur_outlier | -50.378 |
| 05af73c0-44d8-11e9-a8b6-e96f2628bf65 | set my phone's language to english | word_dur_outlier | -50.364 |
| b08f2ef0-4598-11e9-bf4b-216bfa333ac2 | turn on the lights in the bedroom | word_dur_outlier | -50.351 |
| 2d574cb0-4535-11e9-b1e4-e5985dca719e | use a different language | word_dur_outlier | -50.35 |
| 30f8a760-45da-11e9-81ce-69b74fd7e64e | switch on the lights in the bedroom | word_dur_outlier | -50.348 |
| 6d96a180-44d2-11e9-a8b6-e96f2628bf65 | turn the kitchen lights on | word_dur_outlier | -50.343 |
| e462b180-45d3-11e9-9992-dfba019cb646 | turn off the lights | word_dur_outlier | -50.335 |
| 953d2120-444e-11e9-beaa-1f3e1eab7bff | turn on the kitchen lights | word_dur_outlier | -50.32 |
| 7d831de0-4517-11e9-9035-7943ec3b842a | turn the lights on in the kitchen | word_dur_outlier | -50.313 |
| a1c0bb50-4417-11e9-85a0-dd11eb2f13b6 | switch on the kitchen lights | word_dur_outlier | -50.309 |
| 83fd7d90-4419-11e9-85a0-dd11eb2f13b6 | switch off the washroom lights | word_dur_outlier | -50.298 |
| e7ff7180-4479-11e9-a9a5-5dbec3b8816a | increase the temperature in the washroom | word_dur_outlier | -50.282 |
| 9158e1d0-44ed-11e9-a1ea-79ca03012c0e | turn the heat up in the kitchen | word_dur_outlier | -50.273 |
| 15e19ad0-4450-11e9-beaa-1f3e1eab7bff | turn it down | word_dur_outlier | -50.273 |
| e65a6400-45ed-11e9-aa19-e96346c3828f | increase the heating in the bedroom | long_trail_sil | -50.262 |
| ee39d4f0-44ce-11e9-a8b6-e96f2628bf65 | bring me the newspaper | word_dur_outlier | -50.255 |
| c84fef50-44d7-11e9-a8b6-e96f2628bf65 | ok now switch the main language to german | word_dur_outlier | -50.249 |
| ba83c6d0-44d2-11e9-a8b6-e96f2628bf65 | lights on in the washroom | word_dur_outlier | -50.239 |
| a7563250-4513-11e9-9539-7f047cfe24d1 | switch on the washroom lights | word_dur_outlier | -50.222 |
| f0abab00-449c-11e9-a9a5-5dbec3b8816a | turn the washroom lights on | word_dur_outlier | -50.215 |
| 9cf8f6d0-44d7-11e9-a8b6-e96f2628bf65 | set language to korean | word_dur_outlier | -50.215 |
| fe011f40-44d5-11e9-a8b6-e96f2628bf65 | turn the temperature in the bedroom down | word_dur_outlier | -50.208 |
| 8e1d77d0-44eb-11e9-a1ea-79ca03012c0e | use a different language | word_dur_outlier | -50.203 |
| fed7fc10-4479-11e9-a9a5-5dbec3b8816a | increase the temperature in the bathroom | word_dur_outlier | -50.201 |
| 431a84c0-4537-11e9-b1e4-e5985dca719e | increase the sound volume | word_dur_outlier | -50.19 |
| ee94cfb0-459e-11e9-bf4b-216bfa333ac2 | switch the language | word_dur_outlier | -50.183 |
| 7d4cefe0-455d-11e9-aa52-bf2189a03a60 | switch language | long_trail_sil | -50.182 |
| eaec8850-4416-11e9-85a0-dd11eb2f13b6 | turn off the lights | word_dur_outlier | -50.181 |
| fbe8cdf0-44d2-11e9-a8b6-e96f2628bf65 | turn the lights off in the kitchen | word_dur_outlier | -50.163 |
| 86d9e5b0-452e-11e9-b1e4-e5985dca719e | bring me the newspaper | word_dur_outlier | -50.161 |
| 992f3d90-45e8-11e9-b578-494a5b19ab8b | switch on the lights | word_dur_outlier | -50.159 |
| 3b5fd2a0-44d1-11e9-a8b6-e96f2628bf65 | set language to german | word_dur_outlier | -50.157 |
| 71c5ad30-447a-11e9-a9a5-5dbec3b8816a | decrease the temperature in the bathroom | word_dur_outlier | -50.155 |
| 9a6b2420-4594-11e9-9600-8f19ade2128c | put on the music | word_dur_outlier | -50.138 |
| f44a6840-452e-11e9-b1e4-e5985dca719e | ok now switch the main language to chinese | word_dur_outlier | -50.131 |
| 80a79380-45d4-11e9-9992-dfba019cb646 | turn the washroom lights on | word_dur_outlier | -50.127 |
| 04a630f0-4563-11e9-9600-8f19ade2128c | bring me some juice | word_dur_outlier | -50.122 |
| bd2cec00-450d-11e9-9539-7f047cfe24d1 | turn down the volume | word_dur_outlier | -50.097 |
| 8a9a92e0-444c-11e9-beaa-1f3e1eab7bff | turn the heat down in the kitchen | word_dur_outlier | -50.096 |
| 4736aea0-4535-11e9-b1e4-e5985dca719e | language settings | long_trail_sil | -50.092 |
| d0b10030-4464-11e9-beaa-1f3e1eab7bff | i need volume | word_dur_outlier | -50.084 |
| 10270720-44ea-11e9-a1ea-79ca03012c0e | turn up the temperature in the bedroom | word_dur_outlier | -50.07 |
| c0312fa0-45ef-11e9-aa19-e96346c3828f | get me my socks | word_dur_outlier | -50.069 |
| e6a56ce0-44d3-11e9-a8b6-e96f2628bf65 | i need to hear this increase the volume | word_dur_outlier | -50.066 |
| 72160200-4478-11e9-a9a5-5dbec3b8816a | turn the heat up | word_dur_outlier | -50.04 |
| bcc76d40-452a-11e9-a843-8db76f4b5e29 | go get me some juice | word_dur_outlier | -50.04 |
| 6ce6fcf0-4548-11e9-aa52-bf2189a03a60 | turn the temperature in the bedroom up | word_dur_outlier | -50.032 |
| d89c9a80-4413-11e9-85a0-dd11eb2f13b6 | turn up the bedroom heat | word_dur_outlier | -50.019 |
| d8c8a290-44ce-11e9-a8b6-e96f2628bf65 | turn the temperature down in the bathroom | word_dur_outlier | -50.012 |
| b134c2a0-4478-11e9-a9a5-5dbec3b8816a | lights on in the kitchen | word_dur_outlier | -49.998 |
| 537c7f90-4419-11e9-85a0-dd11eb2f13b6 | switch on the bathroom lights | word_dur_outlier | -49.997 |
| 89da7b80-452e-11e9-b1e4-e5985dca719e | get me the newspaper | word_dur_outlier | -49.99 |
| a31d2840-452e-11e9-b1e4-e5985dca719e | go get me some juice | word_dur_outlier | -49.977 |
| 67756b90-44a2-11e9-a9a5-5dbec3b8816a | turn the heat down in the kitchen | word_dur_outlier | -49.973 |
| 81c1b920-44ef-11e9-a1ea-79ca03012c0e | i need to practice my chinese switch the language | word_dur_outlier | -49.956 |
| 71d02290-447c-11e9-a9a5-5dbec3b8816a | this video sound is too low turn up the volume | word_dur_outlier | -49.95 |
| b0acff90-4479-11e9-a9a5-5dbec3b8816a | increase the heating in the kitchen | word_dur_outlier | -49.931 |
| 40b3f7e0-45ee-11e9-aa19-e96346c3828f | play | low_speech_ratio | -49.919 |
| 730f1f10-4528-11e9-a843-8db76f4b5e29 | set my phone's language to korean | word_dur_outlier | -49.918 |
| 81d5b290-447c-11e9-a9a5-5dbec3b8816a | turn it down | word_dur_outlier | -49.917 |
| e50e6030-45e6-11e9-b578-494a5b19ab8b | turn up the temperature in the kitchen | target_phones_at_floor | -49.917 |
| eb37a530-4491-11e9-a9a5-5dbec3b8816a | turn on the lights | long_trail_sil | -49.917 |
| 7f7e5bd0-44ce-11e9-a8b6-e96f2628bf65 | turn the heat up in the washroom | word_dur_outlier | -49.907 |
| 37fe4300-44cf-11e9-a8b6-e96f2628bf65 | set my device to chinese | word_dur_outlier | -49.896 |
| 77b2fab0-44d2-11e9-a8b6-e96f2628bf65 | turn on the lights in the bedroom | word_dur_outlier | -49.866 |
| b3d1ea00-44ec-11e9-a1ea-79ca03012c0e | lights on in the bathroom | word_dur_outlier | -49.864 |
| 6436ad60-4478-11e9-a9a5-5dbec3b8816a | turn the volume down | word_dur_outlier | -49.855 |
| 2b52e3a0-4555-11e9-aa52-bf2189a03a60 | switch the bedroom lights off | word_dur_outlier | -49.839 |
| 03981760-44d6-11e9-a8b6-e96f2628bf65 | turn down the bedroom heat | word_dur_outlier | -49.838 |
| d7285950-447c-11e9-a9a5-5dbec3b8816a | turn up the heat in the kitchen | word_dur_outlier | -49.827 |
| 0d7a1990-447c-11e9-a9a5-5dbec3b8816a | switch off the lights in the kitchen | word_dur_outlier | -49.824 |
| 53dbfdb0-4466-11e9-beaa-1f3e1eab7bff | bring me my shoes | word_dur_outlier | -49.812 |
| b3bb6f60-45ea-11e9-b578-494a5b19ab8b | bring newspaper | word_dur_outlier | -49.787 |
| a9a5f550-447c-11e9-a9a5-5dbec3b8816a | it's too loud turn it down | word_dur_outlier | -49.77 |
| 439bffd0-45f2-11e9-aa19-e96346c3828f | go get me some juice | word_dur_outlier | -49.77 |
| 453fcce0-4412-11e9-85a0-dd11eb2f13b6 | i can't hear that | word_dur_outlier | -49.765 |
| 694d8d80-44cf-11e9-a8b6-e96f2628bf65 | switch on the lights | word_dur_outlier | -49.751 |
| c4be6380-452c-11e9-b1e4-e5985dca719e | turn on the lights in the bedroom | word_dur_outlier | -49.75 |
| b334a480-452c-11e9-b1e4-e5985dca719e | turn the lights on in the kitchen | word_dur_outlier | -49.748 |
| d19fdaa0-45f1-11e9-aa19-e96346c3828f | decrease the heating | word_dur_outlier | -49.747 |
| 1aba81c0-450e-11e9-9539-7f047cfe24d1 | lower the volume | word_dur_outlier | -49.728 |
| 79e1ead0-44e1-11e9-bb82-bdba769643e7 | turn the temperature down in the washroom | word_dur_outlier | -49.719 |
| a997f740-455b-11e9-aa52-bf2189a03a60 | increase the heating in the bathroom | word_dur_outlier | -49.688 |
| e32c31b0-45f1-11e9-aa19-e96346c3828f | turn the heat down in the kitchen | word_dur_outlier | -49.672 |
| 5b5c24e0-45ea-11e9-b578-494a5b19ab8b | turn down the temperature in the bedroom | word_dur_outlier | -49.66 |
| c0cffd30-452a-11e9-a843-8db76f4b5e29 | bring me my socks | word_dur_outlier | -49.647 |
| 0083f9a0-4412-11e9-85a0-dd11eb2f13b6 | turn off the kitchen lights | word_dur_outlier | -49.642 |
| 029f6450-447a-11e9-a9a5-5dbec3b8816a | increase the heating in the bathroom | word_dur_outlier | -49.628 |
| ab6380a0-4478-11e9-a9a5-5dbec3b8816a | turn the lights on in the kitchen | word_dur_outlier | -49.625 |
| 0147d6a0-4556-11e9-aa52-bf2189a03a60 | could you increase the heating please | word_dur_outlier | -49.607 |
| 8a2f5510-44e8-11e9-a1ea-79ca03012c0e | turn down the heat | word_dur_outlier | -49.606 |
| be97f570-4554-11e9-aa52-bf2189a03a60 | turn the bedroom lights on | word_dur_outlier | -49.575 |
| f1f11090-44ce-11e9-a8b6-e96f2628bf65 | bring the newspaper | word_dur_outlier | -49.556 |
| 0887f780-447d-11e9-a9a5-5dbec3b8816a | turn the heat up in the washroom | word_dur_outlier | -49.541 |
| f8966c10-4479-11e9-a9a5-5dbec3b8816a | turn the heat up in the bathroom | word_dur_outlier | -49.52 |
| e8bb3c90-45db-11e9-81ce-69b74fd7e64e | turn up the heat in the washroom | word_dur_outlier | -49.519 |
| 9ad97e80-4561-11e9-9600-8f19ade2128c | turn the temperature in the bedroom up | word_dur_outlier | -49.506 |
| 6146bf20-44d5-11e9-a8b6-e96f2628bf65 | increase the heating in the washroom | word_dur_outlier | -49.502 |
| 49b82c50-45d8-11e9-81ce-69b74fd7e64e | turn down the heat in the bathroom | word_dur_outlier | -49.5 |
| f078ea50-44e0-11e9-bb82-bdba769643e7 | increase the temperature in the bedroom | word_dur_outlier | -49.498 |
| c35267c0-4479-11e9-a9a5-5dbec3b8816a | turn the temperature in the bedroom up | word_dur_outlier | -49.481 |
| 1802bb10-45da-11e9-81ce-69b74fd7e64e | turn the kitchen lights on | word_dur_outlier | -49.476 |
| bf4f8ca0-4507-11e9-a1ea-79ca03012c0e | lights off in the bedroom | target_phones_at_floor | -49.475 |
| 90b68110-45ce-11e9-9992-dfba019cb646 | turn the kitchen lights on | word_dur_outlier | -49.473 |
| ff4ae930-45d9-11e9-81ce-69b74fd7e64e | turn the lights on in the kitchen | word_dur_outlier | -49.471 |
| f6fa0a80-4413-11e9-85a0-dd11eb2f13b6 | increase the temperature in the washroom | word_dur_outlier | -49.464 |
| 2f01c960-452a-11e9-a843-8db76f4b5e29 | change the language | word_dur_outlier | -49.455 |
| 3fa34840-454b-11e9-aa52-bf2189a03a60 | louder | word_dur_outlier | -49.433 |
| c60bd080-447b-11e9-a9a5-5dbec3b8816a | turn on the lights in the bedroom | word_dur_outlier | -49.407 |
| 7dd988a0-44d2-11e9-a8b6-e96f2628bf65 | turn the bedroom lights on | word_dur_outlier | -49.404 |
| 554eb8b0-45f4-11e9-aa19-e96346c3828f | turn down the heat in the bathroom | word_dur_outlier | -49.399 |
| 86a3f7a0-45e9-11e9-b578-494a5b19ab8b | increase the sound volume | word_dur_outlier | -49.398 |
| b725a2e0-452e-11e9-b1e4-e5985dca719e | bring me my shoes | word_dur_outlier | -49.396 |
| 5cc56470-44cf-11e9-a8b6-e96f2628bf65 | turn on the lights | word_dur_outlier | -49.384 |
| 63cb7d90-447a-11e9-a9a5-5dbec3b8816a | turn down the bathroom temperature | word_dur_outlier | -49.373 |
| 78803660-447d-11e9-a9a5-5dbec3b8816a | turn the temperature in the bedroom down | word_dur_outlier | -49.366 |
| fbbf9630-45f2-11e9-aa19-e96346c3828f | turn it up | word_dur_outlier | -49.364 |
| 7f042bb0-452f-11e9-b1e4-e5985dca719e | go get me some juice | word_dur_outlier | -49.358 |
| 54f89760-450d-11e9-9539-7f047cfe24d1 | switch on the lights | word_dur_outlier | -49.357 |
| 52f8c570-446d-11e9-beaa-1f3e1eab7bff | turn sound down | word_dur_outlier | -49.353 |
| 335bbf70-443f-11e9-beaa-1f3e1eab7bff | turn the lights on | word_dur_outlier | -49.352 |
| 7d8052c0-459b-11e9-bf4b-216bfa333ac2 | increase the heating in the bathroom | word_dur_outlier | -49.348 |
| e99b0960-44d7-11e9-a8b6-e96f2628bf65 | set my phone's language to chinese | word_dur_outlier | -49.34 |
| d7e72c80-452c-11e9-b1e4-e5985dca719e | turn on the washroom lights | word_dur_outlier | -49.329 |
| 06faae80-4482-11e9-a9a5-5dbec3b8816a | turn on the washroom lights | target_phones_at_floor | -49.315 |
| 116c9df0-44d3-11e9-a8b6-e96f2628bf65 | switch the lights off in the kitchen | word_dur_outlier | -49.307 |
| 20bce480-44cf-11e9-a8b6-e96f2628bf65 | change the language | word_dur_outlier | -49.294 |
| b129d930-4554-11e9-aa52-bf2189a03a60 | switch the kitchen lights on | word_dur_outlier | -49.294 |
| c8f9ed90-446c-11e9-beaa-1f3e1eab7bff | turn the lights on in the kitchen | word_dur_outlier | -49.266 |
| 68fceb30-447c-11e9-a9a5-5dbec3b8816a | i need to hear this increase the volume | word_dur_outlier | -49.255 |
| 7db1aa10-45ea-11e9-b578-494a5b19ab8b | increase the volume | word_dur_outlier | -49.248 |
| 54942f80-4479-11e9-a9a5-5dbec3b8816a | this video sound is too low turn up the volume | word_dur_outlier | -49.233 |
| d2909960-44d7-11e9-a8b6-e96f2628bf65 | ok now switch the main language to korean | word_dur_outlier | -49.232 |
| b0d07380-45e1-11e9-81ce-69b74fd7e64e | turn on the lights in the bedroom | word_dur_outlier | -49.207 |
| 2c20a110-44eb-11e9-a1ea-79ca03012c0e | bring me my socks | word_dur_outlier | -49.197 |
| a8cd9fb0-4419-11e9-85a0-dd11eb2f13b6 | i can't hear that | word_dur_outlier | -49.195 |
| ebf0adf0-45ef-11e9-aa19-e96346c3828f | set the language | word_dur_outlier | -49.185 |
| 2d411e20-449c-11e9-a9a5-5dbec3b8816a | turn the volume up | word_dur_outlier | -49.182 |
| e413f490-447b-11e9-a9a5-5dbec3b8816a | turn on the washroom lights | word_dur_outlier | -49.171 |
| 0c8b61a0-451d-11e9-9035-7943ec3b842a | ok now switch the main language to korean | word_dur_outlier | -49.162 |
| af0000f0-447b-11e9-a9a5-5dbec3b8816a | switch on the lights in the kitchen | word_dur_outlier | -49.158 |
| 62926a50-4417-11e9-85a0-dd11eb2f13b6 | turn the heat up | word_dur_outlier | -49.145 |
| d28b1a90-4468-11e9-beaa-1f3e1eab7bff | bring me my socks | word_dur_outlier | -49.144 |
| 1362ebb0-44ff-11e9-a1ea-79ca03012c0e | turn the lights on in the kitchen | word_dur_outlier | -49.143 |
| 8bdbd540-45e8-11e9-b578-494a5b19ab8b | pause the music | word_dur_outlier | -49.131 |
| dead3b90-4478-11e9-a9a5-5dbec3b8816a | turn on the bathroom lights | word_dur_outlier | -49.126 |
| 060352c0-451d-11e9-9035-7943ec3b842a | ok now switch the main language to german | word_dur_outlier | -49.094 |
| 2f8bce00-4537-11e9-b1e4-e5985dca719e | turn sound up | word_dur_outlier | -49.089 |
| 6563a4f0-44d6-11e9-a8b6-e96f2628bf65 | turn down the heat in the bathroom | word_dur_outlier | -49.087 |
| 90d85210-44eb-11e9-a1ea-79ca03012c0e | change the language | word_dur_outlier | -49.058 |
| 904c6e30-4419-11e9-85a0-dd11eb2f13b6 | turn it up | word_dur_outlier | -49.044 |
| a88ebe10-452e-11e9-b1e4-e5985dca719e | get me my socks | word_dur_outlier | -49.039 |
| f3a3bfb0-4478-11e9-a9a5-5dbec3b8816a | turn the lights off in the kitchen | word_dur_outlier | -49.038 |
| 2309eae0-4555-11e9-aa52-bf2189a03a60 | turn the bedroom lights off | word_dur_outlier | -49.036 |
| 8e903410-446d-11e9-beaa-1f3e1eab7bff | turn up the heat in the kitchen | word_dur_outlier | -49.034 |
| 6be3d580-44df-11e9-a8b6-e96f2628bf65 | turn volume up | word_dur_outlier | -49.022 |
| 7dcb5080-4411-11e9-85a0-dd11eb2f13b6 | turn down the heat | word_dur_outlier | -48.983 |
| 5a7d8b10-45f2-11e9-aa19-e96346c3828f | bring my shoes | word_dur_outlier | -48.977 |
| 61578420-45ea-11e9-b578-494a5b19ab8b | turn down the bedroom heat | word_dur_outlier | -48.972 |
| 29245760-44f3-11e9-a1ea-79ca03012c0e | change the language | word_dur_outlier | -48.965 |
| e1ca8b10-44ce-11e9-a8b6-e96f2628bf65 | decrease the heating in the bathroom | word_dur_outlier | -48.928 |
| 46da20b0-447a-11e9-a9a5-5dbec3b8816a | decrease the heating in the bedroom | word_dur_outlier | -48.922 |
| 6e6fb400-45f1-11e9-aa19-e96346c3828f | could you increase the heating please | word_dur_outlier | -48.909 |
| 7493d910-4411-11e9-85a0-dd11eb2f13b6 | turn up the heat | word_dur_outlier | -48.903 |
| 86e924c0-452a-11e9-a843-8db76f4b5e29 | turn the washroom lights off | word_dur_outlier | -48.895 |
| 82e9bc90-452a-11e9-a843-8db76f4b5e29 | i need to practice my english switch the language | word_dur_outlier | -48.872 |
| 49161740-44d8-11e9-a8b6-e96f2628bf65 | turn on the lights | word_dur_outlier | -48.867 |
| 0f716700-44cf-11e9-a8b6-e96f2628bf65 | get me my shoes | word_dur_outlier | -48.858 |
| 01a2be40-460e-11e9-bc65-55b32b211b66 | turn up the bedroom heat | word_dur_outlier | -48.854 |
| 8f233160-44d2-11e9-a8b6-e96f2628bf65 | switch the bedroom lights on | word_dur_outlier | -48.847 |
| ae1c8950-447c-11e9-a9a5-5dbec3b8816a | it's too loud turn the volume down | word_dur_outlier | -48.845 |
| 9d72a820-452e-11e9-b1e4-e5985dca719e | bring some juice | word_dur_outlier | -48.844 |
| 167c9650-44d4-11e9-a8b6-e96f2628bf65 | turn sound down | word_dur_outlier | -48.841 |
| fcfe7a70-45d4-11e9-9992-dfba019cb646 | turn volume up | word_dur_outlier | -48.837 |
| ae84ca00-4419-11e9-85a0-dd11eb2f13b6 | too quiet | word_dur_outlier | -48.835 |
| d651cc40-4478-11e9-a9a5-5dbec3b8816a | switch on the washroom lights | word_dur_outlier | -48.815 |
| 4e922410-447a-11e9-a9a5-5dbec3b8816a | turn the temperature down in the washroom | word_dur_outlier | -48.812 |
| 4916e770-45d1-11e9-9992-dfba019cb646 | set my device to chinese | word_dur_outlier | -48.799 |
| f1583050-44ec-11e9-a1ea-79ca03012c0e | lights off in the washroom | word_dur_outlier | -48.785 |
| 100587c0-446e-11e9-beaa-1f3e1eab7bff | turn the temperature down in the bathroom | word_dur_outlier | -48.778 |
| 504b2080-443f-11e9-beaa-1f3e1eab7bff | turn down the volume | word_dur_outlier | -48.725 |
| 60ba99d0-44d7-11e9-a8b6-e96f2628bf65 | switch languages | word_dur_outlier | -48.72 |
| 5f201500-4419-11e9-85a0-dd11eb2f13b6 | turn off the kitchen lights | word_dur_outlier | -48.713 |
| 35cf5510-44cf-11e9-a8b6-e96f2628bf65 | set language to english | word_dur_outlier | -48.71 |
| 907594e0-4478-11e9-a9a5-5dbec3b8816a | switch on the lamp | word_dur_outlier | -48.705 |
| 688fda80-4419-11e9-85a0-dd11eb2f13b6 | switch the lights off in the kitchen | word_dur_outlier | -48.702 |
| 93ce2ff0-44df-11e9-a8b6-e96f2628bf65 | i need volume | word_dur_outlier | -48.693 |
| f7716f50-4411-11e9-85a0-dd11eb2f13b6 | switch on the bathroom lights | word_dur_outlier | -48.693 |
| 2b3e0810-44d1-11e9-a8b6-e96f2628bf65 | change the language | word_dur_outlier | -48.684 |
| 063aa8f0-4479-11e9-a9a5-5dbec3b8816a | turn the bedroom lights off | word_dur_outlier | -48.682 |
| 09eef700-447c-11e9-a9a5-5dbec3b8816a | turn the lights off in the kitchen | word_dur_outlier | -48.681 |
| 71a1cad0-45d5-11e9-9992-dfba019cb646 | decrease audio volume | word_dur_outlier | -48.67 |
| e355f740-45e5-11e9-b578-494a5b19ab8b | more heat | word_dur_outlier | -48.65 |
| 556c5050-44d7-11e9-a8b6-e96f2628bf65 | switch the language | word_dur_outlier | -48.638 |
| 1099b7a0-4451-11e9-beaa-1f3e1eab7bff | set my phone's language to german | word_dur_outlier | -48.632 |
| 3ef6e9d0-44d6-11e9-a8b6-e96f2628bf65 | turn the heat down in the washroom | word_dur_outlier | -48.624 |
| c3694a80-44ce-11e9-a8b6-e96f2628bf65 | decrease the heating in the bedroom | word_dur_outlier | -48.62 |
| bac994f0-447b-11e9-a9a5-5dbec3b8816a | turn the kitchen lights on | word_dur_outlier | -48.618 |
| 6e85e410-4541-11e9-b1e4-e5985dca719e | turn the bathroom lights on | word_dur_outlier | -48.613 |
| 1f0656c0-4412-11e9-85a0-dd11eb2f13b6 | turn off the washroom lights | word_dur_outlier | -48.604 |
| e1a30110-452a-11e9-a843-8db76f4b5e29 | go get me my shoes | word_dur_outlier | -48.56 |
| 04eac060-4529-11e9-a843-8db76f4b5e29 | bring me my shoes | word_dur_outlier | -48.56 |
| 9b50f050-44d0-11e9-a8b6-e96f2628bf65 | switch on the lights | word_dur_outlier | -48.544 |
| ad8ed290-451c-11e9-9035-7943ec3b842a | allow a different language | word_dur_outlier | -48.54 |
| 7ebe1ce0-447d-11e9-a9a5-5dbec3b8816a | turn the bedroom heat down | word_dur_outlier | -48.539 |
| 5287c840-447a-11e9-a9a5-5dbec3b8816a | turn down the heat in the washroom | word_dur_outlier | -48.533 |
| 893e4910-450e-11e9-9539-7f047cfe24d1 | turn the lights off in the kitchen | word_dur_outlier | -48.518 |
| 5fa289d0-4479-11e9-a9a5-5dbec3b8816a | turn sound down | word_dur_outlier | -48.503 |
| c6e42250-452f-11e9-b1e4-e5985dca719e | ok now switch the main language to chinese | word_dur_outlier | -48.498 |
| 75407c10-447a-11e9-a9a5-5dbec3b8816a | decrease the heating in the bathroom | word_dur_outlier | -48.444 |
| 54c7ae30-45cf-11e9-9992-dfba019cb646 | turn on the lights in the bedroom | target_phones_at_floor | -48.444 |
| b13407a0-452e-11e9-b1e4-e5985dca719e | go get me my socks | word_dur_outlier | -48.443 |
| bf3e8d30-4479-11e9-a9a5-5dbec3b8816a | turn up the temperature in the bedroom | word_dur_outlier | -48.416 |
| 6b5f4e30-4419-11e9-85a0-dd11eb2f13b6 | lights off in the kitchen | word_dur_outlier | -48.402 |
| c91b20d0-44d2-11e9-a8b6-e96f2628bf65 | turn on the bathroom lights | word_dur_outlier | -48.398 |
| 57144c50-4419-11e9-85a0-dd11eb2f13b6 | lights on in the bathroom | word_dur_outlier | -48.387 |
| 4f754d90-4479-11e9-a9a5-5dbec3b8816a | i couldn't hear anything turn up the volume | word_dur_outlier | -48.383 |
| 987ac810-44df-11e9-a8b6-e96f2628bf65 | switch language | word_dur_outlier | -48.356 |
| 6b803e70-44ef-11e9-a1ea-79ca03012c0e | ok now switch the main language to korean | word_dur_outlier | -48.347 |
| 97bed930-452e-11e9-b1e4-e5985dca719e | bring me some juice | word_dur_outlier | -48.338 |
| dfb542d0-44d2-11e9-a8b6-e96f2628bf65 | lights on in the bathroom | word_dur_outlier | -48.323 |
| d446b2a0-447b-11e9-a9a5-5dbec3b8816a | lights on in the bedroom | word_dur_outlier | -48.292 |
| 97474f90-447b-11e9-a9a5-5dbec3b8816a | turn off the lamp | word_dur_outlier | -48.287 |
| 333c45e0-45c6-11e9-8ec0-7bf21d1cfe30 | switch on the bathroom lights | word_dur_outlier | -48.281 |
| 6bffd630-45d5-11e9-9992-dfba019cb646 | turn sound down | word_dur_outlier | -48.276 |
| cefa6f40-4614-11e9-bc65-55b32b211b66 | bring me my shoes | word_dur_outlier | -48.256 |
| 031ff370-44d1-11e9-a8b6-e96f2628bf65 | bring the newspaper | word_dur_outlier | -48.239 |
| ea75f1b0-4527-11e9-a843-8db76f4b5e29 | turn the heat down | word_dur_outlier | -48.222 |
| 45d15010-4526-11e9-a843-8db76f4b5e29 | decrease the temperature | word_dur_outlier | -48.191 |
| efb7acc0-460a-11e9-bc65-55b32b211b66 | turn on the lights in the bedroom | word_dur_outlier | -48.175 |
| 48323870-443f-11e9-beaa-1f3e1eab7bff | turn up the volume | word_dur_outlier | -48.144 |
| f67825d0-45bf-11e9-8ec0-7bf21d1cfe30 | turn on the lights | word_dur_outlier | -48.144 |
| 1d7afc40-4609-11e9-bc65-55b32b211b66 | bring me my shoes | word_dur_outlier | -48.122 |
| d3421b40-4478-11e9-a9a5-5dbec3b8816a | turn the washroom lights on | word_dur_outlier | -48.114 |
| a1686cc0-45c5-11e9-8ec0-7bf21d1cfe30 | turn up the heat | word_dur_outlier | -48.112 |
| e6fc15d0-447a-11e9-a9a5-5dbec3b8816a | set language to korean | word_dur_outlier | -48.109 |
| d3152ab0-452f-11e9-b1e4-e5985dca719e | ok now switch the main language to english | word_dur_outlier | -48.093 |
| 4ce200d0-452f-11e9-b1e4-e5985dca719e | turn the heat down in the bathroom | word_dur_outlier | -48.086 |
| 9346c8c0-44e5-11e9-bb82-bdba769643e7 | set my phone's language to english | word_dur_outlier | -48.076 |
| 91d6ded0-45c6-11e9-8ec0-7bf21d1cfe30 | that's too quiet | word_dur_outlier | -48.071 |
| 1d95c9a0-447c-11e9-a9a5-5dbec3b8816a | turn the bedroom lights off | word_dur_outlier | -48.068 |
| ab7b6e10-447b-11e9-a9a5-5dbec3b8816a | turn the lights on in the kitchen | word_dur_outlier | -48.062 |
| 1216c100-451d-11e9-9035-7943ec3b842a | ok now switch the main language to english | word_dur_outlier | -48.058 |
| a4e23f90-4528-11e9-a843-8db76f4b5e29 | increase the sound | word_dur_outlier | -48.049 |
| 6e121b10-447a-11e9-a9a5-5dbec3b8816a | turn the heat down in the bathroom | word_dur_outlier | -48.033 |
| bdd4fb60-44d7-11e9-a8b6-e96f2628bf65 | ok now switch the main language to chinese | word_dur_outlier | -48.006 |
| db006a20-44ce-11e9-a8b6-e96f2628bf65 | turn down the heat in the bathroom | word_dur_outlier | -48.0 |
| 710a27f0-44d3-11e9-a8b6-e96f2628bf65 | turn volume up | word_dur_outlier | -47.986 |
| d2df6380-45c5-11e9-8ec0-7bf21d1cfe30 | switch on the lamp | word_dur_outlier | -47.969 |
| 03ac2f70-4535-11e9-b1e4-e5985dca719e | bring my socks | word_dur_outlier | -47.96 |
| 954f2fd0-44cd-11e9-a8b6-e96f2628bf65 | play the music | word_dur_outlier | -47.958 |
| 6610d0d0-45c6-11e9-8ec0-7bf21d1cfe30 | switch off the washroom lights | word_dur_outlier | -47.956 |
| 9a8b59e0-45e2-11e9-81ce-69b74fd7e64e | turn on the lights | word_dur_outlier | -47.956 |
| b8ad9ad0-45d0-11e9-9992-dfba019cb646 | turn the heat down in the kitchen | word_dur_outlier | -47.949 |
| 0473b810-44db-11e9-a8b6-e96f2628bf65 | i need volume | word_dur_outlier | -47.927 |
| bf96afe0-4598-11e9-bf4b-216bfa333ac2 | turn the bathroom lights on | word_dur_outlier | -47.899 |
| 52f04310-44f3-11e9-a1ea-79ca03012c0e | ok now switch the main language to german | word_dur_outlier | -47.887 |
| 26215820-4515-11e9-9035-7943ec3b842a | set my phone's language to korean | word_dur_outlier | -47.879 |
| 1e7226a0-44ce-11e9-a8b6-e96f2628bf65 | this video sound is too low turn up the volume | word_dur_outlier | -47.87 |
| 9488c0a0-44cf-11e9-a8b6-e96f2628bf65 | play the music | word_dur_outlier | -47.868 |
| ccdbef20-45df-11e9-81ce-69b74fd7e64e | turn down the heat in the bathroom | word_dur_outlier | -47.844 |
| 574ea630-45da-11e9-81ce-69b74fd7e64e | lights on in the washroom | word_dur_outlier | -47.822 |
| 182c98f0-45d4-11e9-9992-dfba019cb646 | turn the lamp on | word_dur_outlier | -47.817 |
| 827f00c0-4512-11e9-9539-7f047cfe24d1 | set language to english | word_dur_outlier | -47.815 |
| 9be041b0-45c5-11e9-8ec0-7bf21d1cfe30 | turn up the temperature | word_dur_outlier | -47.81 |
| 70f4ce60-44d7-11e9-a8b6-e96f2628bf65 | open language settings | word_dur_outlier | -47.802 |
| a0e4e900-4411-11e9-85a0-dd11eb2f13b6 | turn on the kitchen lights | word_dur_outlier | -47.795 |
| d00084d0-4478-11e9-a9a5-5dbec3b8816a | turn on the washroom lights | word_dur_outlier | -47.783 |
| 860bc030-45f2-11e9-aa19-e96346c3828f | ok now switch the main language to chinese | word_dur_outlier | -47.781 |
| 227765c0-44cf-11e9-a8b6-e96f2628bf65 | switch the language | word_dur_outlier | -47.776 |
| 126a2540-452a-11e9-a843-8db76f4b5e29 | go get me my socks | word_dur_outlier | -47.739 |
| e7230d30-45d7-11e9-81ce-69b74fd7e64e | turn the temperature in the bedroom down | word_dur_outlier | -47.738 |
| d24c2c70-44ce-11e9-a8b6-e96f2628bf65 | decrease the heating in the washroom | word_dur_outlier | -47.731 |
| 0e089d50-44d1-11e9-a8b6-e96f2628bf65 | bring some juice | word_dur_outlier | -47.7 |
| 1d9e64d0-452f-11e9-b1e4-e5985dca719e | turn down the temperature in the bedroom | word_dur_outlier | -47.695 |
| 5ef50c70-45d1-11e9-9992-dfba019cb646 | i need to practice my chinese switch the language | word_dur_outlier | -47.681 |
| a596e700-44cf-11e9-a8b6-e96f2628bf65 | turn the lamp off | word_dur_outlier | -47.673 |
| d09fde50-45c6-11e9-8ec0-7bf21d1cfe30 | bring socks | word_dur_outlier | -47.669 |
| 4e27d200-4555-11e9-aa52-bf2189a03a60 | turn it up | word_dur_outlier | -47.665 |
| 10935f80-44d4-11e9-a8b6-e96f2628bf65 | turn volume down | word_dur_outlier | -47.641 |
| c1bd9fe0-44da-11e9-a8b6-e96f2628bf65 | turn volume up | word_dur_outlier | -47.635 |
| 7aab1ef0-4478-11e9-a9a5-5dbec3b8816a | turn down the heat | word_dur_outlier | -47.622 |
| 0b154690-44d4-11e9-a8b6-e96f2628bf65 | decrease volume | word_dur_outlier | -47.595 |
| 476365a0-4411-11e9-85a0-dd11eb2f13b6 | turn off the lights | word_dur_outlier | -47.587 |
| aadfac20-45a0-11e9-bf4b-216bfa333ac2 | it's too loud turn the volume down | word_dur_outlier | -47.584 |
| 5ea17770-44cf-11e9-a8b6-e96f2628bf65 | turn off the lights | word_dur_outlier | -47.563 |
| c35e1460-4525-11e9-a843-8db76f4b5e29 | turn up the heat in the kitchen | word_dur_outlier | -47.516 |
| 8263c080-4526-11e9-a843-8db76f4b5e29 | decrease the temperature in the bedroom | word_dur_outlier | -47.499 |
| ed4b5890-45c6-11e9-8ec0-7bf21d1cfe30 | more heat | word_dur_outlier | -47.494 |
| 70aa8dd0-45ba-11e9-8ec0-7bf21d1cfe30 | bring my shoes | word_dur_outlier | -47.485 |
| f45973c0-447b-11e9-a9a5-5dbec3b8816a | turn on the bathroom lights | word_dur_outlier | -47.475 |
| 11db80e0-4419-11e9-85a0-dd11eb2f13b6 | turn on the washroom lights | word_dur_outlier | -47.473 |
| 76719680-44d1-11e9-a8b6-e96f2628bf65 | turn the volume down | word_dur_outlier | -47.47 |
| e7442ef0-45c5-11e9-8ec0-7bf21d1cfe30 | switch off the lamp | word_dur_outlier | -47.466 |
| dd62e990-452e-11e9-b1e4-e5985dca719e | set the language | word_dur_outlier | -47.466 |
| 9bc31260-45e9-11e9-b578-494a5b19ab8b | turn the kitchen temperature down | word_dur_outlier | -47.466 |
| 719b6ad0-4528-11e9-a843-8db76f4b5e29 | turn the bedroom lights off | word_dur_outlier | -47.458 |
| d86b6d10-45ef-11e9-aa19-e96346c3828f | allow a different language | word_dur_outlier | -47.454 |
| 0279d380-4541-11e9-b1e4-e5985dca719e | turn the volume down | word_dur_outlier | -47.434 |
| 674ed750-44cf-11e9-a8b6-e96f2628bf65 | turn the lights on | word_dur_outlier | -47.403 |
| 6a97c160-447a-11e9-a9a5-5dbec3b8816a | turn down the heat in the bathroom | word_dur_outlier | -47.371 |
| e1c74cd0-4478-11e9-a9a5-5dbec3b8816a | turn the bathroom lights on | word_dur_outlier | -47.362 |
| 1a6e0e40-44f4-11e9-a1ea-79ca03012c0e | turn up the heat | word_dur_outlier | -47.339 |
| 8259b4b0-45f2-11e9-aa19-e96346c3828f | set my device to chinese | word_dur_outlier | -47.337 |
| d15e28a0-45ef-11e9-aa19-e96346c3828f | bring my shoes | word_dur_outlier | -47.336 |
| b1aa9c00-44d2-11e9-a8b6-e96f2628bf65 | switch on the washroom lights | word_dur_outlier | -47.278 |
| 455f7530-4607-11e9-bc65-55b32b211b66 | turn volume up | word_dur_outlier | -47.277 |
| 63073a50-45c6-11e9-8ec0-7bf21d1cfe30 | turn off the washroom lights | word_dur_outlier | -47.249 |
| a926f770-45d3-11e9-9992-dfba019cb646 | switch on the washroom lights | word_dur_outlier | -47.194 |
| 977ba7f0-4529-11e9-a843-8db76f4b5e29 | turn the lights on | word_dur_outlier | -47.191 |
| dd4b6b90-44ce-11e9-a8b6-e96f2628bf65 | turn the heat down in the bathroom | word_dur_outlier | -47.181 |
| 222d3130-452e-11e9-b1e4-e5985dca719e | increase the sound volume | word_dur_outlier | -47.175 |
| b5b13a10-4528-11e9-a843-8db76f4b5e29 | turn the sound up | word_dur_outlier | -47.165 |
| f972b8c0-446d-11e9-beaa-1f3e1eab7bff | decrease the heating in the bedroom | word_dur_outlier | -47.122 |
| 3dbfcd90-44cf-11e9-a8b6-e96f2628bf65 | ok now switch the main language to german | word_dur_outlier | -47.114 |
| 0a8643d0-4512-11e9-9539-7f047cfe24d1 | bring the newspaper | word_dur_outlier | -47.078 |
| 3c314fa0-4522-11e9-a843-8db76f4b5e29 | turn down the volume | word_dur_outlier | -47.072 |
| 6933fa80-455d-11e9-aa52-bf2189a03a60 | allow a different language | word_dur_outlier | -47.069 |
| 59c10b30-4529-11e9-a843-8db76f4b5e29 | less heat | word_dur_outlier | -47.043 |
| 424035d0-45f1-11e9-aa19-e96346c3828f | lower the volume | word_dur_outlier | -47.033 |
| 1b40e480-4479-11e9-a9a5-5dbec3b8816a | lights off in the washroom | word_dur_outlier | -47.029 |
| 0a722820-4529-11e9-a843-8db76f4b5e29 | turn the kitchen temperature up | word_dur_outlier | -47.006 |
| 4cb898e0-45c9-11e9-8ec0-7bf21d1cfe30 | switch off the washroom lights | word_dur_outlier | -46.993 |
| 591f66e0-44cf-11e9-a8b6-e96f2628bf65 | turn the washroom lights off | word_dur_outlier | -46.993 |
| 814dc6e0-4419-11e9-85a0-dd11eb2f13b6 | turn off the washroom lights | word_dur_outlier | -46.969 |
| 9f0bd480-4417-11e9-85a0-dd11eb2f13b6 | turn on the kitchen lights | word_dur_outlier | -46.958 |
| ee8858d0-447b-11e9-a9a5-5dbec3b8816a | lights on in the washroom | word_dur_outlier | -46.946 |
| a4d9a670-460c-11e9-bc65-55b32b211b66 | turn sound down | word_dur_outlier | -46.945 |
| 4c947e10-4524-11e9-a843-8db76f4b5e29 | make the music louder | word_dur_outlier | -46.92 |
| 2f8b8200-460a-11e9-bc65-55b32b211b66 | turn down the volume | word_dur_outlier | -46.861 |
| 4f1c76c0-454b-11e9-aa52-bf2189a03a60 | increase the sound | word_dur_outlier | -46.852 |
| 3122c780-44d0-11e9-a8b6-e96f2628bf65 | i couldn't hear anything turn up the volume | word_dur_outlier | -46.819 |
| 8424fa50-44eb-11e9-a1ea-79ca03012c0e | go get me my shoes | word_dur_outlier | -46.815 |
| 7f2c3bf0-45c5-11e9-8ec0-7bf21d1cfe30 | switch off the lights | word_dur_outlier | -46.754 |
| eb3bda60-44d2-11e9-a8b6-e96f2628bf65 | switch the lights off | word_dur_outlier | -46.75 |
| f9b76bd0-44ce-11e9-a8b6-e96f2628bf65 | bring me some juice | word_dur_outlier | -46.732 |
| cdc4a880-44ce-11e9-a8b6-e96f2628bf65 | turn the heat down in the washroom | word_dur_outlier | -46.633 |
| f2fc1850-4518-11e9-9035-7943ec3b842a | turn the temperature down in the washroom | word_dur_outlier | -46.593 |
| 54ba1b80-44d0-11e9-a8b6-e96f2628bf65 | it's too loud turn the volume down | word_dur_outlier | -46.554 |
| 46125700-45f2-11e9-aa19-e96346c3828f | bring me my socks | word_dur_outlier | -46.524 |
| b9d23000-4554-11e9-aa52-bf2189a03a60 | turn on the lights in the bedroom | word_dur_outlier | -46.52 |
| 725cdc50-44f7-11e9-a1ea-79ca03012c0e | turn the bathroom lights on | word_dur_outlier | -46.517 |
| 3eb8f260-45c6-11e9-8ec0-7bf21d1cfe30 | turn off the kitchen lights | word_dur_outlier | -46.511 |
| c3b2cd60-45d0-11e9-9992-dfba019cb646 | turn the temperature in the bedroom down | word_dur_outlier | -46.492 |
| 79b46490-45c5-11e9-8ec0-7bf21d1cfe30 | switch on the lights | word_dur_outlier | -46.473 |
| ec1ad9d0-4500-11e9-a1ea-79ca03012c0e | ok now switch the main language to german | word_dur_outlier | -46.458 |
| 34afca00-447c-11e9-a9a5-5dbec3b8816a | lights off in the washroom | word_dur_outlier | -46.455 |
| 7c31d9e0-4413-11e9-85a0-dd11eb2f13b6 | turn sound down | word_dur_outlier | -46.408 |
| 875fb2f0-44eb-11e9-a1ea-79ca03012c0e | turn down the volume | word_dur_outlier | -46.384 |
| 4c439740-4419-11e9-85a0-dd11eb2f13b6 | turn on the bathroom lights | word_dur_outlier | -46.371 |
| cf008dd0-4524-11e9-a843-8db76f4b5e29 | lights on in the bedroom | word_dur_outlier | -46.351 |
| 427f2130-450d-11e9-9539-7f047cfe24d1 | turn on the lights | word_dur_outlier | -46.31 |
| 22e4ec60-45c6-11e9-8ec0-7bf21d1cfe30 | switch on the washroom lights | word_dur_outlier | -46.303 |
| 8ef9fda0-45c6-11e9-8ec0-7bf21d1cfe30 | too quiet | word_dur_outlier | -46.303 |
| b27899c0-4527-11e9-a843-8db76f4b5e29 | turn the lights on | word_dur_outlier | -46.227 |
| ffbe1710-450d-11e9-9539-7f047cfe24d1 | make the music louder | word_dur_outlier | -46.221 |
| 44edf8d0-4411-11e9-85a0-dd11eb2f13b6 | turn on the lights | word_dur_outlier | -46.189 |
| 23897230-44f4-11e9-a1ea-79ca03012c0e | turn down the heat | word_dur_outlier | -46.183 |
| 0fd74520-45c9-11e9-8ec0-7bf21d1cfe30 | switch on the washroom lights | word_dur_outlier | -46.161 |
| bdbde290-4527-11e9-a843-8db76f4b5e29 | turn the lights off | word_dur_outlier | -46.118 |
| 6d3cb680-4526-11e9-a843-8db76f4b5e29 | turn the temperature in the bedroom down | word_dur_outlier | -46.112 |
| c0909e70-45d3-11e9-9992-dfba019cb646 | turn down the volume | word_dur_outlier | -46.107 |
| 0a083600-4519-11e9-9035-7943ec3b842a | turn the heat down in the bathroom | word_dur_outlier | -46.093 |
| 6f650290-45c7-11e9-8ec0-7bf21d1cfe30 | turn down the bedroom heat | word_dur_outlier | -46.09 |
| 876d01e0-45c6-11e9-8ec0-7bf21d1cfe30 | increase the sound | word_dur_outlier | -46.089 |
| f1292290-4453-11e9-beaa-1f3e1eab7bff | turn volume up | word_dur_outlier | -46.072 |
| b4796800-45c5-11e9-8ec0-7bf21d1cfe30 | turn down the temperature | word_dur_outlier | -46.046 |
| c09bde60-44e9-11e9-a1ea-79ca03012c0e | lower the volume | word_dur_outlier | -46.035 |
| 68d239a0-44e8-11e9-a1ea-79ca03012c0e | turn down the volume | word_dur_outlier | -46.005 |
| d7519620-44d2-11e9-a8b6-e96f2628bf65 | switch on the bathroom lights | word_dur_outlier | -45.973 |
| defc2b60-4527-11e9-a843-8db76f4b5e29 | turn the heat up | word_dur_outlier | -45.941 |
| 642c9dd0-44d1-11e9-a8b6-e96f2628bf65 | turn the washroom lights off | word_dur_outlier | -45.898 |
| 3df24600-45d1-11e9-9992-dfba019cb646 | set the language | word_dur_outlier | -45.839 |
| d91d4850-4478-11e9-a9a5-5dbec3b8816a | lights on in the washroom | word_dur_outlier | -45.816 |
| 61f0a270-44cf-11e9-a8b6-e96f2628bf65 | pause the music | word_dur_outlier | -45.811 |
| 7d87b200-4478-11e9-a9a5-5dbec3b8816a | turn the heat down | word_dur_outlier | -45.793 |
| 322ebb90-45c8-11e9-8ec0-7bf21d1cfe30 | set my phone's language to chinese | word_dur_outlier | -45.766 |
| 4b14b290-4479-11e9-a9a5-5dbec3b8816a | i need to hear this increase the volume | word_dur_outlier | -45.729 |
| 2c0300e0-45f1-11e9-aa19-e96346c3828f | turn sound down | word_dur_outlier | -45.699 |
| 47885540-452e-11e9-b1e4-e5985dca719e | turn volume down | word_dur_outlier | -45.651 |
| 3721b320-4526-11e9-a843-8db76f4b5e29 | increase the temperature in the bathroom | word_dur_outlier | -45.633 |
| e8450f00-4416-11e9-85a0-dd11eb2f13b6 | turn on the lights | word_dur_outlier | -45.584 |
| adaac930-44d3-11e9-a8b6-e96f2628bf65 | i need volume | word_dur_outlier | -45.546 |
| 89641e80-45e8-11e9-b578-494a5b19ab8b | turn the lights on in the kitchen | word_dur_outlier | -45.538 |
| ba37f950-44e9-11e9-a1ea-79ca03012c0e | this video sound is too low turn up the volume | word_dur_outlier | -45.538 |
| 8cfabea0-447b-11e9-a9a5-5dbec3b8816a | turn on the lamp | word_dur_outlier | -45.527 |
| 76202d10-44cf-11e9-a8b6-e96f2628bf65 | turn the volume up | word_dur_outlier | -45.515 |
| 851b85e0-45c8-11e9-8ec0-7bf21d1cfe30 | turn off the lights | word_dur_outlier | -45.455 |
| 4680a380-44d1-11e9-a8b6-e96f2628bf65 | ok now switch the main language to german | word_dur_outlier | -45.448 |
| 595e7b30-455d-11e9-aa52-bf2189a03a60 | bring shoes | word_dur_outlier | -45.421 |
| 516907f0-45d1-11e9-9992-dfba019cb646 | ok now switch the main language to korean | word_dur_outlier | -45.419 |
| 8ddd36c0-4478-11e9-a9a5-5dbec3b8816a | turn on the lamp | word_dur_outlier | -45.392 |
| acc754c0-44d8-11e9-a8b6-e96f2628bf65 | turn down the volume | word_dur_outlier | -45.365 |
| 6b3095c0-45c9-11e9-8ec0-7bf21d1cfe30 | increase the sound | word_dur_outlier | -45.34 |
| a3de5830-44e8-11e9-a1ea-79ca03012c0e | turn on the lamp | word_dur_outlier | -45.26 |
| 85e5d050-443f-11e9-beaa-1f3e1eab7bff | turn on the lamp | word_dur_outlier | -45.257 |
| a84261d0-45e9-11e9-b578-494a5b19ab8b | turn down the volume | word_dur_outlier | -45.22 |
| 5a58b4c0-44d0-11e9-a8b6-e96f2628bf65 | could you increase the heating | word_dur_outlier | -45.167 |
| 05a2cef0-44eb-11e9-a1ea-79ca03012c0e | switch the language | word_dur_outlier | -45.01 |
| f79f7380-45da-11e9-81ce-69b74fd7e64e | i need volume | word_dur_outlier | -45.007 |
| 3e3101d0-4412-11e9-85a0-dd11eb2f13b6 | i need volume | word_dur_outlier | -44.976 |
| d3884120-45da-11e9-81ce-69b74fd7e64e | turn volume up | word_dur_outlier | -44.975 |
| ee5bff90-44a5-11e9-a9a5-5dbec3b8816a | turn sound down | word_dur_outlier | -44.932 |
| a8d69f50-44e8-11e9-a1ea-79ca03012c0e | turn up the volume | word_dur_outlier | -44.87 |
| 2b777040-45d1-11e9-9992-dfba019cb646 | go get me my shoes | word_dur_outlier | -44.846 |
| 47cdfc80-44fc-11e9-a1ea-79ca03012c0e | increase the sound volume | word_dur_outlier | -44.751 |
| 35fdd530-4479-11e9-a9a5-5dbec3b8816a | i need volume | word_dur_outlier | -44.649 |
| c7c3f8a0-44fb-11e9-a1ea-79ca03012c0e | turn the lights on in the kitchen | word_dur_outlier | -44.622 |
| fcf226b0-4419-11e9-85a0-dd11eb2f13b6 | turn sound down | word_dur_outlier | -44.497 |
| 725ad810-45c9-11e9-8ec0-7bf21d1cfe30 | too quiet | word_dur_outlier | -44.418 |
| 7cea3740-452d-11e9-b1e4-e5985dca719e | lower the volume | word_dur_outlier | -44.388 |
| 12f47e30-451a-11e9-9035-7943ec3b842a | switch on the lights in the bedroom | word_dur_outlier | -44.377 |
| 8916a890-4529-11e9-a843-8db76f4b5e29 | turn the bedroom heat down | word_dur_outlier | -44.345 |
| 947a6080-45c6-11e9-8ec0-7bf21d1cfe30 | far too quiet | word_dur_outlier | -44.334 |
| 58182ea0-4554-11e9-aa52-bf2189a03a60 | turn down the heat | word_dur_outlier | -44.323 |
| 3b99dfb0-4524-11e9-a843-8db76f4b5e29 | turn the lights off | word_dur_outlier | -44.215 |
| 36c2f7b0-452e-11e9-b1e4-e5985dca719e | turn the sound up | word_dur_outlier | -44.107 |
| e1b05630-45e8-11e9-b578-494a5b19ab8b | turn volume up | word_dur_outlier | -44.067 |
| 4e46b500-44ef-11e9-a1ea-79ca03012c0e | set the language | word_dur_outlier | -43.941 |
| c9026810-4527-11e9-a843-8db76f4b5e29 | turn the volume up | word_dur_outlier | -43.887 |
| 8b8dd4b0-4419-11e9-85a0-dd11eb2f13b6 | turn volume up | word_dur_outlier | -43.714 |
| e665b9f0-4411-11e9-85a0-dd11eb2f13b6 | turn on the washroom lights | word_dur_outlier | -43.568 |
| 2a3f9e70-45cf-11e9-9992-dfba019cb646 | turn the lamp on | word_dur_outlier | -43.533 |
| 0e73c7e0-45a5-11e9-bf4b-216bfa333ac2 | far too loud | word_dur_outlier | -43.516 |
| 2ccd8b60-45c6-11e9-8ec0-7bf21d1cfe30 | turn on the bathroom lights | word_dur_outlier | -43.442 |
| 907d1220-447c-11e9-a9a5-5dbec3b8816a | lower the volume | word_dur_outlier | -43.315 |
| ba0626f0-45c5-11e9-8ec0-7bf21d1cfe30 | turn down the heat | word_dur_outlier | -42.931 |
| ebf92990-4517-11e9-9035-7943ec3b842a | turn sound up | word_dur_outlier | -42.577 |
| 181b7600-4594-11e9-9600-8f19ade2128c | turn on the lights | word_dur_outlier | -42.48 |
| 6ece82b0-4479-11e9-a9a5-5dbec3b8816a | lower the volume | word_dur_outlier | -41.854 |
| 85b9d2a0-45d1-11e9-9992-dfba019cb646 | turn the volume up | word_dur_outlier | -41.557 |
| 927957d0-45af-11e9-bf4b-216bfa333ac2 | turn up the heat in the washroom | align_failed | None |
| b9aaee40-446a-11e9-beaa-1f3e1eab7bff | switch on the bathroom lights | align_failed | None |
| 3aef8500-451b-11e9-9035-7943ec3b842a | decrease the temperature in the bathroom | audio_dropout | None |
| 305d9ae0-4611-11e9-bc65-55b32b211b66 | decrease the temperature in the washroom | align_failed | None |
| f19927e0-4613-11e9-bc65-55b32b211b66 | turn up the bathroom temperature | align_failed | None |
| 61a30460-44df-11e9-a8b6-e96f2628bf65 | switch off the washroom lights | align_failed | None |
| 9f8b19c0-44df-11e9-a8b6-e96f2628bf65 | increase the sound | align_failed | None |
| 69d5fcc0-44e2-11e9-bb82-bdba769643e7 | i need to practice my german switch the language | align_failed | None |
| 02ad4180-45ef-11e9-aa19-e96346c3828f | increase the temperature in the kitchen | align_failed | None |
| f8b1d3f0-44d4-11e9-a8b6-e96f2628bf65 | ok now switch the main language to korean | align_failed | None |
| 93bd2480-44d5-11e9-a8b6-e96f2628bf65 | turn the lamp off | align_failed | None |
| d2b61830-44d6-11e9-a8b6-e96f2628bf65 | volume mute | target_phones_at_floor | None |
| 90d88210-454c-11e9-aa52-bf2189a03a60 | switch off the lights | align_failed | None |
| ba9f19c0-4550-11e9-aa52-bf2189a03a60 | switch the language | align_failed | None |
| c9bd7340-45ee-11e9-aa19-e96346c3828f | lights on in the washroom | target_phones_at_floor | None |
| 006a0b70-45f3-11e9-aa19-e96346c3828f | turn off the washroom lights | align_failed | None |
| 8551deb0-45f5-11e9-aa19-e96346c3828f | i need to practice my english switch the language | align_failed | None |
| c12e5dd0-444e-11e9-beaa-1f3e1eab7bff | turn the bathroom lights on | align_failed | None |
| 4859ee30-450f-11e9-9539-7f047cfe24d1 | increase the temperature in the bedroom | align_failed | None |
| bf810dd0-4510-11e9-9539-7f047cfe24d1 | switch on the lights in the kitchen | align_failed | None |
| 86600130-4472-11e9-a9a5-5dbec3b8816a | kitchen heat down | align_failed | None |
| eacdc080-45e9-11e9-b578-494a5b19ab8b | switch off the lamp | align_failed | None |
| 8a78b3c0-44e0-11e9-bb82-bdba769643e7 | set language to korean | align_failed | None |
| ec81dec0-455d-11e9-aa52-bf2189a03a60 | set my phone's language to korean | align_failed | None |
| e801e890-45e4-11e9-b578-494a5b19ab8b | turn off the lights in the bedroom | align_failed | None |
| 02484450-45d2-11e9-9992-dfba019cb646 | turn on the lights in the bedroom | align_failed | None |
| 585ff790-4508-11e9-9539-7f047cfe24d1 | turn on the lights | align_failed | None |
| 2acafd40-45c9-11e9-8ec0-7bf21d1cfe30 | bring me the newspaper | align_failed | None |
| f6c6c1a0-4528-11e9-a843-8db76f4b5e29 | switch on the lights in the bedroom | align_failed | None |
