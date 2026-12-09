# AFH-400 v3.3 Leaderboard

[English](../README.md) · [简体中文](../README.zh-CN.md) · [日本語](../README.ja.md)

Scoring: NFC-normalized exact Top-1 match against every accepted output. Ties are ordered by micro-CER.

**Correct/MiB** divides the AFH-400 correct count by the published weight file size in MiB (1,048,576 bytes). Larger values indicate more correct answers per MiB. File sources are listed in [`models.json`](models.json).

## Official systems (13)

| Rank | Model | Family | Provenance | AFH-400 | Added 100 | Prior 300 | Correct/MiB |
|---:|---|---|---|---:|---:|---:|---:|
| 1 | [Gemini 3.1 Pro (High)](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-1-pro/) | Gemini | Official service · user-supplied run | 384/400 (96.0%) | 100/100 | 284/300 | — |
| 2 | [Gemini 3.7 Flash (High)](https://ai.google.dev/gemini-api/docs/models) | Gemini | Official service · user-supplied run | 382/400 (95.5%) | 99/100 | 283/300 | — |
| 3 | [Nagamochi v1 Stage 2 (Q5_K_M)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage2-gguf) | Nagamochi | Official upstream | 233/400 (58.2%) | 79/100 | 154/300 | 3.08 (75.67 MiB) |
| 4 | [Nagamochi v1 Stage 2 (BF16)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage2) | Nagamochi | Official upstream | 233/400 (58.2%) | 81/100 | 152/300 | 1.23 (190.08 MiB) |
| 5 | [Zenz v2.5 medium (official BF16)](https://huggingface.co/Miwa-Keita/zenz-v2.5-medium) | Zenz | Official upstream | 216/400 (54.0%) | 77/100 | 139/300 | 0.37 (590.36 MiB) |
| 6 | [Jinen v2 small official (Q5_K_M)](https://huggingface.co/togatogah/jinen-v2-small.gguf) † | Jinen | Official upstream | 180/400 (45.0%) | 68/100 | 112/300 | 2.33 (77.36 MiB) |
| 7 | [Nagamochi v1 Stage 1 (BF16)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage1) | Nagamochi | Official upstream | 178/400 (44.5%) | 76/100 | 102/300 | 0.94 (190.08 MiB) |
| 8 | [Zenz v3.1 small (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.1-small-gguf) | Zenz | Official upstream | 172/400 (43.0%) | 72/100 | 100/300 | 2.44 (70.45 MiB) |
| 9 | [Zenz v3.1 small (FP32)](https://huggingface.co/Miwa-Keita/zenz-v3.1-small) | Zenz | Official upstream | 171/400 (42.8%) | 72/100 | 99/300 | 0.99 (172.53 MiB) |
| 10 | [Zenz v3.2 small (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.2-small-gguf) † | Zenz | Official upstream | 152/400 (38.0%) | 68/100 | 84/300 | 2.16 (70.45 MiB) |
| 11 | [Jinen v1 small (Q5_K_M)](https://huggingface.co/togatogah/jinen-v1-small.gguf) | Jinen | Official upstream | 132/400 (33.0%) | 61/100 | 71/300 | 1.56 (84.39 MiB) |
| 12 | [Zenz v3.2 xsmall (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.2-xsmall-gguf) | Zenz | Official upstream | 123/400 (30.8%) | 66/100 | 57/300 | 6.15 (20.00 MiB) |
| 13 | [Google 日本語入力 3.34.6260.0 (desktop TSF Top-1)](https://www.google.co.jp/ime/) | Google IME | Official product | 118/400 (29.5%) | 55/100 | 63/300 | — |

<details>
<summary>Show all 30 systems, including unofficial / experimental entries</summary>

| Rank | Model | Family | Provenance | AFH-400 | Added 100 | Prior 300 | Correct/MiB |
|---:|---|---|---|---:|---:|---:|---:|
| 1 | [Gemini 3.1 Pro (High)](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-1-pro/) | Gemini | Official service · user-supplied run | 384/400 (96.0%) | 100/100 | 284/300 | — |
| 2 | [Gemini 3.7 Flash (High)](https://ai.google.dev/gemini-api/docs/models) | Gemini | Official service · user-supplied run | 382/400 (95.5%) | 99/100 | 283/300 | — |
| 3 | [Nagamochi v1 Stage 2 (Q5_K_M)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage2-gguf) | Nagamochi | Official upstream | 233/400 (58.2%) | 79/100 | 154/300 | 3.08 (75.67 MiB) |
| 4 | [Nagamochi v1 Stage 2 (BF16)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage2) | Nagamochi | Official upstream | 233/400 (58.2%) | 81/100 | 152/300 | 1.23 (190.08 MiB) |
| 5 | Zenz v2.5 medium α0.5 merge (Q5_K_M) | Zenz | ⚠️ **Unofficial / experimental** | 222/400 (55.5%) | 79/100 | 143/300 | — |
| 6 | [Zenz v2.5 medium (official BF16)](https://huggingface.co/Miwa-Keita/zenz-v2.5-medium) | Zenz | Official upstream | 216/400 (54.0%) | 77/100 | 139/300 | 0.37 (590.36 MiB) |
| 7 | [Jinen v2 small official (Q5_K_M)](https://huggingface.co/togatogah/jinen-v2-small.gguf) † | Jinen | Official upstream | 180/400 (45.0%) | 68/100 | 112/300 | 2.33 (77.36 MiB) |
| 8 | [Nagamochi v1 Stage 1 (BF16)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage1) | Nagamochi | Official upstream | 178/400 (44.5%) | 76/100 | 102/300 | 0.94 (190.08 MiB) |
| 9 | Zenz v3.1 Aozora last2 cp100 α0.5 (Q5) | Zenz | ⚠️ **Unofficial / experimental** | 177/400 (44.2%) | 71/100 | 106/300 | — |
| 10 | [Zenz v3.1 small (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.1-small-gguf) | Zenz | Official upstream | 172/400 (43.0%) | 72/100 | 100/300 | 2.44 (70.45 MiB) |
| 11 | Zenz v3.1 Aozora last2 cp100 α0.75 (Q5) | Zenz | ⚠️ **Unofficial / experimental** | 172/400 (43.0%) | 72/100 | 100/300 | — |
| 12 | [Zenz v3.1 small (FP32)](https://huggingface.co/Miwa-Keita/zenz-v3.1-small) | Zenz | Official upstream | 171/400 (42.8%) | 72/100 | 99/300 | 0.99 (172.53 MiB) |
| 13 | Zenz v3.1 Aozora ctx64 full cp100 (Q5) | Zenz | ⚠️ **Unofficial / experimental** | 169/400 (42.2%) | 71/100 | 98/300 | — |
| 14 | Zenz 3.2+ anime/dictionary v2 α0.75 (Q5_K_M) | Zenz | ⚠️ **Unofficial / experimental** | 158/400 (39.5%) | 69/100 | 89/300 | — |
| 15 | Zenz v3.2 reconstructed ctx64 cp75 (Q5) | Zenz | ⚠️ **Unofficial / experimental** | 154/400 (38.5%) | 70/100 | 84/300 | — |
| 16 | Zenz v3.2 hard cp20 α0.75 (Q5) | Zenz | ⚠️ **Unofficial / experimental** | 153/400 (38.2%) | 69/100 | 84/300 | — |
| 17 | Zenz v3.2 hard cp20 (Q5) | Zenz | ⚠️ **Unofficial / experimental** | 153/400 (38.2%) | 70/100 | 83/300 | — |
| 18 | [Zenz v3.2 small (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.2-small-gguf) † | Zenz | Official upstream | 152/400 (38.0%) | 68/100 | 84/300 | 2.16 (70.45 MiB) |
| 19 | Zenz v3.2 hard cp20 α0.5 (Q5) | Zenz | ⚠️ **Unofficial / experimental** | 150/400 (37.5%) | 67/100 | 83/300 | — |
| 20 | Zenz v3.2 hard cp20 F32 merge (Q5) | Zenz | ⚠️ **Unofficial / experimental** | 150/400 (37.5%) | 68/100 | 82/300 | — |
| 21 | Zenz v3.2 hard cp20 α0.875 (Q5) | Zenz | ⚠️ **Unofficial / experimental** | 149/400 (37.2%) | 67/100 | 82/300 | — |
| 22 | Jinen v7 cp1750 (Q5_K_M) | Jinen | ⚠️ **Unofficial / experimental** | 148/400 (37.0%) | 66/100 | 82/300 | — |
| 23 | Jinen safe α0.75 (Q5_K_M) | Jinen | ⚠️ **Unofficial / experimental** | 147/400 (36.8%) | 64/100 | 83/300 | — |
| 24 | Jinen safe α0.50 (Q5_K_M) | Jinen | ⚠️ **Unofficial / experimental** | 141/400 (35.2%) | 61/100 | 80/300 | — |
| 25 | Jinen safe α0.25 (Q5_K_M) | Jinen | ⚠️ **Unofficial / experimental** | 137/400 (34.2%) | 61/100 | 76/300 | — |
| 26 | [Jinen v1 small (Q5_K_M)](https://huggingface.co/togatogah/jinen-v1-small.gguf) | Jinen | Official upstream | 132/400 (33.0%) | 61/100 | 71/300 | 1.56 (84.39 MiB) |
| 27 | [Zenz v3.2 xsmall (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.2-xsmall-gguf) | Zenz | Official upstream | 123/400 (30.8%) | 66/100 | 57/300 | 6.15 (20.00 MiB) |
| 28 | [Google 日本語入力 3.34.6260.0 (desktop TSF Top-1)](https://www.google.co.jp/ime/) | Google IME | Official product | 118/400 (29.5%) | 55/100 | 63/300 | — |
| 29 | Shion v4.4 (FP32 greedy) † | Shion | ⚠️ **Unofficial / experimental** | 96/400 (24.0%) | 60/100 | 36/300 | — |
| 30 | Shion v4.4 (INT8 greedy) | Shion | ⚠️ **Unofficial / experimental** | 94/400 (23.5%) | 57/100 | 37/300 | — |

</details>

**Official** describes artifact provenance only; upstream authors did not submit or endorse these scores.

**⚠️ Unofficial / experimental** includes local fine-tunes, merges, reconstructed checkpoints, and in-house continuations. See [`models.json`](models.json) for itemized provenance.

† Zenz v3.2 small, Jinen v2 small, and Shion v4.4 FP32 were used as equally weighted reference families during aggregate difficulty calibration of the added 100 items. The other 27 systems were not used for selection.

Hosted-model rows marked as user-supplied preserve the submitted outputs and file hashes, but the benchmark runner did not independently attest service-side model routing or reasoning settings.
