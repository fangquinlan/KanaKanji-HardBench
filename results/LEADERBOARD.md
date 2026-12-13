# AFH-400 v3.3 Leaderboard

[English](../README.md) · [简体中文](../README.zh-CN.md) · [日本語](../README.ja.md)

Scoring: NFC-normalized exact Top-1 match against every accepted output. Ties are ordered by micro-CER.

**Correct/MiB** divides the AFH-400 correct count by the published weight file size in MiB (1,048,576 bytes). Larger values indicate more correct answers per MiB. File sources are listed in [`models.json`](models.json).
The ratio excludes the default dictionary for [Nagamochi + azooKey](../methodology/METHODOLOGY.md#nagamochi-with-azookey) (30.78 MiB) and the bundled dictionaries for [Mitsume](../methodology/METHODOLOGY.md#mitsume-v1-protocol) (155.70–155.71 MiB). Mitsume labels describe the published weights.

## Official systems (29)

| Rank | Model | Family | Provenance | AFH-400 | Added 100 | Prior 300 | Correct/MiB |
|---:|---|---|---|---:|---:|---:|---:|
| 1 | [OpenAI 6.2 Astra (Low)](https://developers.openai.com/api/docs/models) | OpenAI | Official service · user-supplied run | 390/400 (97.5%) ‡ | 100/100 | 290/300 | — |
| 2 | [Mitsume v1 medium (FP16)](https://huggingface.co/sizumita/mitsume-v1-medium) | Mitsume | Official upstream | 280/400 (70.0%) | 85/100 | 195/300 | 0.66 (422.46 MiB) |
| 3 | [Mitsume v1 medium (MLX INT4)](https://huggingface.co/sizumita/mitsume-v1-medium-mlx) | Mitsume | Official upstream | 265/400 (66.2%) | 83/100 | 182/300 | 1.40 (189.60 MiB) |
| 4 | [Nagamochi v1 Stage 2 (Q5_K_M) + azooKey](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage2-gguf) | Nagamochi | Official upstream | 235/400 (58.8%) | 79/100 | 156/300 | 3.11 (75.67 MiB) |
| 5 | [Nagamochi v1 Stage 2 (Q5_K_M)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage2-gguf) | Nagamochi | Official upstream | 233/400 (58.2%) | 79/100 | 154/300 | 3.08 (75.67 MiB) |
| 6 | [Nagamochi v1 Stage 2 (BF16)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage2) | Nagamochi | Official upstream | 233/400 (58.2%) | 81/100 | 152/300 | 1.23 (190.08 MiB) |
| 7 | [Mitsume v1 small (MLX INT8)](https://huggingface.co/sizumita/mitsume-v1-small-mlx) | Mitsume | Official upstream | 220/400 (55.0%) | 75/100 | 145/300 | 3.97 (55.43 MiB) |
| 8 | [Mitsume v1 small (FP16)](https://huggingface.co/sizumita/mitsume-v1-small) | Mitsume | Official upstream | 218/400 (54.5%) | 76/100 | 142/300 | 2.61 (83.54 MiB) |
| 9 | [Zenz v2.5 medium (official BF16)](https://huggingface.co/Miwa-Keita/zenz-v2.5-medium) | Zenz | Official upstream | 216/400 (54.0%) | 77/100 | 139/300 | 0.37 (590.36 MiB) |
| 10 | [Mitsume v1 xsmall (FP16)](https://huggingface.co/sizumita/mitsume-v1-xsmall) | Mitsume | Official upstream | 201/400 (50.2%) | 76/100 | 125/300 | 3.95 (50.87 MiB) |
| 11 | [Mitsume v1 xsmall (MLX INT8)](https://huggingface.co/sizumita/mitsume-v1-xsmall-mlx) | Mitsume | Official upstream | 200/400 (50.0%) | 74/100 | 126/300 | 5.88 (34.00 MiB) |
| 12 | [Jinen v2 small official (Q5_K_M)](https://huggingface.co/togatogah/jinen-v2-small.gguf) † | Jinen | Official upstream | 180/400 (45.0%) | 68/100 | 112/300 | 2.33 (77.36 MiB) |
| 13 | [Nagamochi v1 Stage 1 (Q5_K_M) + azooKey](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage1-gguf) | Nagamochi | Official upstream | 180/400 (45.0%) | 76/100 | 104/300 | 2.38 (75.67 MiB) |
| 14 | [Nagamochi v1 Stage 1 (BF16)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage1) | Nagamochi | Official upstream | 178/400 (44.5%) | 76/100 | 102/300 | 0.94 (190.08 MiB) |
| 15 | [Nagamochi v1 Stage 1 (Q5_K_M)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage1-gguf) | Nagamochi | Official upstream | 176/400 (44.0%) | 76/100 | 100/300 | 2.33 (75.67 MiB) |
| 16 | [Zenz v3.1 small (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.1-small-gguf) | Zenz | Official upstream | 172/400 (43.0%) | 72/100 | 100/300 | 2.44 (70.45 MiB) |
| 17 | [Zenz v3.1 small (FP32)](https://huggingface.co/Miwa-Keita/zenz-v3.1-small) | Zenz | Official upstream | 171/400 (42.8%) | 72/100 | 99/300 | 0.99 (172.53 MiB) |
| 18 | [Sweet-Zenz v1.2 small (Q8_0)](https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-small-gguf) | Sweet-Zenz | Official upstream | 168/400 (42.0%) | 72/100 | 96/300 | 1.78 (94.39 MiB) |
| 19 | [Mitsume v1 nano (FP16)](https://huggingface.co/sizumita/mitsume-v1-nano) | Mitsume | Official upstream | 164/400 (41.0%) | 71/100 | 93/300 | 8.70 (18.85 MiB) |
| 20 | [Mitsume v1 nano (MLX INT8)](https://huggingface.co/sizumita/mitsume-v1-nano-mlx) | Mitsume | Official upstream | 160/400 (40.0%) | 70/100 | 90/300 | 12.81 (12.49 MiB) |
| 21 | [Daifuku prototype v1 ctx256 (IQ4_XS)](https://huggingface.co/haruuuuu-1256/daifuku-prototype-v1) | Daifuku | Official upstream | 156/400 (39.0%) | 65/100 | 91/300 | 3.52 (44.30 MiB) |
| 22 | [Zenz v3.2 small (BF16)](https://huggingface.co/Miwa-Keita/zenz-v3.2-small) | Zenz | Official upstream | 153/400 (38.2%) | 69/100 | 84/300 | 0.89 (172.53 MiB) |
| 23 | [Zenz v3.2 small (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.2-small-gguf) † | Zenz | Official upstream | 152/400 (38.0%) | 68/100 | 84/300 | 2.16 (70.45 MiB) |
| 24 | [Jinen v1 small (Q5_K_M)](https://huggingface.co/togatogah/jinen-v1-small.gguf) | Jinen | Official upstream | 132/400 (33.0%) | 61/100 | 71/300 | 1.56 (84.39 MiB) |
| 25 | [Zenz v3.5 xsmall (Q8_0)](https://huggingface.co/Miwa-Keita/zenz-v3.5-xsmall-gguf) | Zenz | Official upstream | 125/400 (31.2%) | 63/100 | 62/300 | 2.24 (55.71 MiB) |
| 26 | [Zenz v3.2 xsmall (BF16)](https://huggingface.co/Miwa-Keita/zenz-v3.2-xsmall) | Zenz | Official upstream | 125/400 (31.2%) | 67/100 | 58/300 | 2.91 (42.94 MiB) |
| 27 | [Zenz v3.2 xsmall (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.2-xsmall-gguf) | Zenz | Official upstream | 123/400 (30.8%) | 66/100 | 57/300 | 6.15 (20.00 MiB) |
| 28 | [Google 日本語入力 3.34.6260.0 (desktop TSF Top-1)](https://www.google.co.jp/ime/) | Google IME | Official product | 118/400 (29.5%) | 55/100 | 63/300 | — |
| 29 | [Sweet-Zenz v1.2 xsmall (Q8_0)](https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-xsmall-gguf) | Sweet-Zenz | Official upstream | 112/400 (28.0%) | 63/100 | 49/300 | 4.56 (24.58 MiB) |

‡ Astra scored 100/100 on the added round. A review of the 10 misses found 3 reasonable alternatives to the answer key, 2 cases combining ambiguous context with an overlong answer, 3 cases where the correct term appeared inside an explanation, and 2 conversion errors. [Item review](../methodology/METHODOLOGY.md#hosted-model-reference).

<details>
<summary>Show all 46 systems, including unofficial / experimental entries</summary>

| Rank | Model | Family | Provenance | AFH-400 | Added 100 | Prior 300 | Correct/MiB |
|---:|---|---|---|---:|---:|---:|---:|
| 1 | [OpenAI 6.2 Astra (Low)](https://developers.openai.com/api/docs/models) | OpenAI | Official service · user-supplied run | 390/400 (97.5%) ‡ | 100/100 | 290/300 | — |
| 2 | [Mitsume v1 medium (FP16)](https://huggingface.co/sizumita/mitsume-v1-medium) | Mitsume | Official upstream | 280/400 (70.0%) | 85/100 | 195/300 | 0.66 (422.46 MiB) |
| 3 | [Mitsume v1 medium (MLX INT4)](https://huggingface.co/sizumita/mitsume-v1-medium-mlx) | Mitsume | Official upstream | 265/400 (66.2%) | 83/100 | 182/300 | 1.40 (189.60 MiB) |
| 4 | [Nagamochi v1 Stage 2 (Q5_K_M) + azooKey](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage2-gguf) | Nagamochi | Official upstream | 235/400 (58.8%) | 79/100 | 156/300 | 3.11 (75.67 MiB) |
| 5 | [Nagamochi v1 Stage 2 (Q5_K_M)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage2-gguf) | Nagamochi | Official upstream | 233/400 (58.2%) | 79/100 | 154/300 | 3.08 (75.67 MiB) |
| 6 | [Nagamochi v1 Stage 2 (BF16)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage2) | Nagamochi | Official upstream | 233/400 (58.2%) | 81/100 | 152/300 | 1.23 (190.08 MiB) |
| 7 | Zenz v2.5 medium α0.5 merge (Q5_K_M) | Zenz | ⚠️ **Unofficial / experimental** | 222/400 (55.5%) | 79/100 | 143/300 | — |
| 8 | [Mitsume v1 small (MLX INT8)](https://huggingface.co/sizumita/mitsume-v1-small-mlx) | Mitsume | Official upstream | 220/400 (55.0%) | 75/100 | 145/300 | 3.97 (55.43 MiB) |
| 9 | [Mitsume v1 small (FP16)](https://huggingface.co/sizumita/mitsume-v1-small) | Mitsume | Official upstream | 218/400 (54.5%) | 76/100 | 142/300 | 2.61 (83.54 MiB) |
| 10 | [Zenz v2.5 medium (official BF16)](https://huggingface.co/Miwa-Keita/zenz-v2.5-medium) | Zenz | Official upstream | 216/400 (54.0%) | 77/100 | 139/300 | 0.37 (590.36 MiB) |
| 11 | [Mitsume v1 xsmall (FP16)](https://huggingface.co/sizumita/mitsume-v1-xsmall) | Mitsume | Official upstream | 201/400 (50.2%) | 76/100 | 125/300 | 3.95 (50.87 MiB) |
| 12 | [Mitsume v1 xsmall (MLX INT8)](https://huggingface.co/sizumita/mitsume-v1-xsmall-mlx) | Mitsume | Official upstream | 200/400 (50.0%) | 74/100 | 126/300 | 5.88 (34.00 MiB) |
| 13 | [Jinen v2 small official (Q5_K_M)](https://huggingface.co/togatogah/jinen-v2-small.gguf) † | Jinen | Official upstream | 180/400 (45.0%) | 68/100 | 112/300 | 2.33 (77.36 MiB) |
| 14 | [Nagamochi v1 Stage 1 (Q5_K_M) + azooKey](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage1-gguf) | Nagamochi | Official upstream | 180/400 (45.0%) | 76/100 | 104/300 | 2.38 (75.67 MiB) |
| 15 | [Nagamochi v1 Stage 1 (BF16)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage1) | Nagamochi | Official upstream | 178/400 (44.5%) | 76/100 | 102/300 | 0.94 (190.08 MiB) |
| 16 | Zenz v3.1 Aozora last2 cp100 α0.5 (Q5) | Zenz | ⚠️ **Unofficial / experimental** | 177/400 (44.2%) | 71/100 | 106/300 | — |
| 17 | [Nagamochi v1 Stage 1 (Q5_K_M)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage1-gguf) | Nagamochi | Official upstream | 176/400 (44.0%) | 76/100 | 100/300 | 2.33 (75.67 MiB) |
| 18 | [Zenz v3.1 small (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.1-small-gguf) | Zenz | Official upstream | 172/400 (43.0%) | 72/100 | 100/300 | 2.44 (70.45 MiB) |
| 19 | Zenz v3.1 Aozora last2 cp100 α0.75 (Q5) | Zenz | ⚠️ **Unofficial / experimental** | 172/400 (43.0%) | 72/100 | 100/300 | — |
| 20 | [Zenz v3.1 small (FP32)](https://huggingface.co/Miwa-Keita/zenz-v3.1-small) | Zenz | Official upstream | 171/400 (42.8%) | 72/100 | 99/300 | 0.99 (172.53 MiB) |
| 21 | Zenz v3.1 Aozora ctx64 full cp100 (Q5) | Zenz | ⚠️ **Unofficial / experimental** | 169/400 (42.2%) | 71/100 | 98/300 | — |
| 22 | [Sweet-Zenz v1.2 small (Q8_0)](https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-small-gguf) | Sweet-Zenz | Official upstream | 168/400 (42.0%) | 72/100 | 96/300 | 1.78 (94.39 MiB) |
| 23 | [Mitsume v1 nano (FP16)](https://huggingface.co/sizumita/mitsume-v1-nano) | Mitsume | Official upstream | 164/400 (41.0%) | 71/100 | 93/300 | 8.70 (18.85 MiB) |
| 24 | [Mitsume v1 nano (MLX INT8)](https://huggingface.co/sizumita/mitsume-v1-nano-mlx) | Mitsume | Official upstream | 160/400 (40.0%) | 70/100 | 90/300 | 12.81 (12.49 MiB) |
| 25 | Zenz 3.2+ anime/dictionary v2 α0.75 (Q5_K_M) | Zenz | ⚠️ **Unofficial / experimental** | 158/400 (39.5%) | 69/100 | 89/300 | — |
| 26 | [Daifuku prototype v1 ctx256 (IQ4_XS)](https://huggingface.co/haruuuuu-1256/daifuku-prototype-v1) | Daifuku | Official upstream | 156/400 (39.0%) | 65/100 | 91/300 | 3.52 (44.30 MiB) |
| 27 | Zenz v3.2 reconstructed ctx64 cp75 (Q5) | Zenz | ⚠️ **Unofficial / experimental** | 154/400 (38.5%) | 70/100 | 84/300 | — |
| 28 | Zenz v3.2 hard cp20 α0.75 (Q5) | Zenz | ⚠️ **Unofficial / experimental** | 153/400 (38.2%) | 69/100 | 84/300 | — |
| 29 | Zenz v3.2 hard cp20 (Q5) | Zenz | ⚠️ **Unofficial / experimental** | 153/400 (38.2%) | 70/100 | 83/300 | — |
| 30 | [Zenz v3.2 small (BF16)](https://huggingface.co/Miwa-Keita/zenz-v3.2-small) | Zenz | Official upstream | 153/400 (38.2%) | 69/100 | 84/300 | 0.89 (172.53 MiB) |
| 31 | [Zenz v3.2 small (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.2-small-gguf) † | Zenz | Official upstream | 152/400 (38.0%) | 68/100 | 84/300 | 2.16 (70.45 MiB) |
| 32 | Zenz v3.2 hard cp20 α0.5 (Q5) | Zenz | ⚠️ **Unofficial / experimental** | 150/400 (37.5%) | 67/100 | 83/300 | — |
| 33 | Zenz v3.2 hard cp20 F32 merge (Q5) | Zenz | ⚠️ **Unofficial / experimental** | 150/400 (37.5%) | 68/100 | 82/300 | — |
| 34 | Zenz v3.2 hard cp20 α0.875 (Q5) | Zenz | ⚠️ **Unofficial / experimental** | 149/400 (37.2%) | 67/100 | 82/300 | — |
| 35 | Jinen v7 cp1750 (Q5_K_M) | Jinen | ⚠️ **Unofficial / experimental** | 148/400 (37.0%) | 66/100 | 82/300 | — |
| 36 | Jinen safe α0.75 (Q5_K_M) | Jinen | ⚠️ **Unofficial / experimental** | 147/400 (36.8%) | 64/100 | 83/300 | — |
| 37 | Jinen safe α0.50 (Q5_K_M) | Jinen | ⚠️ **Unofficial / experimental** | 141/400 (35.2%) | 61/100 | 80/300 | — |
| 38 | Jinen safe α0.25 (Q5_K_M) | Jinen | ⚠️ **Unofficial / experimental** | 137/400 (34.2%) | 61/100 | 76/300 | — |
| 39 | [Jinen v1 small (Q5_K_M)](https://huggingface.co/togatogah/jinen-v1-small.gguf) | Jinen | Official upstream | 132/400 (33.0%) | 61/100 | 71/300 | 1.56 (84.39 MiB) |
| 40 | [Zenz v3.5 xsmall (Q8_0)](https://huggingface.co/Miwa-Keita/zenz-v3.5-xsmall-gguf) | Zenz | Official upstream | 125/400 (31.2%) | 63/100 | 62/300 | 2.24 (55.71 MiB) |
| 41 | [Zenz v3.2 xsmall (BF16)](https://huggingface.co/Miwa-Keita/zenz-v3.2-xsmall) | Zenz | Official upstream | 125/400 (31.2%) | 67/100 | 58/300 | 2.91 (42.94 MiB) |
| 42 | [Zenz v3.2 xsmall (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.2-xsmall-gguf) | Zenz | Official upstream | 123/400 (30.8%) | 66/100 | 57/300 | 6.15 (20.00 MiB) |
| 43 | [Google 日本語入力 3.34.6260.0 (desktop TSF Top-1)](https://www.google.co.jp/ime/) | Google IME | Official product | 118/400 (29.5%) | 55/100 | 63/300 | — |
| 44 | [Sweet-Zenz v1.2 xsmall (Q8_0)](https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-xsmall-gguf) | Sweet-Zenz | Official upstream | 112/400 (28.0%) | 63/100 | 49/300 | 4.56 (24.58 MiB) |
| 45 | Shion v4.4 (FP32 greedy) † | Shion | ⚠️ **Unofficial / experimental** | 96/400 (24.0%) | 60/100 | 36/300 | — |
| 46 | Shion v4.4 (INT8 greedy) | Shion | ⚠️ **Unofficial / experimental** | 94/400 (23.5%) | 57/100 | 37/300 | — |

</details>

**Official** describes artifact provenance only; upstream authors did not submit or endorse these scores.

**⚠️ Unofficial / experimental** includes local fine-tunes, merges, reconstructed checkpoints, and in-house continuations. See [`models.json`](models.json) for itemized provenance.

† Zenz v3.2 small, Jinen v2 small, and Shion v4.4 FP32 were used as equally weighted reference families during aggregate difficulty calibration of the added 100 items. The other 43 systems were not used for selection.

Hosted-model rows marked as user-supplied preserve the submitted outputs and file hashes, but the benchmark runner did not independently attest service-side model routing or reasoning settings.
