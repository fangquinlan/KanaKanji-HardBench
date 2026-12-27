# KanaKanji HardBench

**English** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

KanaKanji HardBench is a difficult, variant-aware benchmark and reproducible leaderboard for Japanese kana-kanji conversion models and desktop IMEs. The current release, **AFH-400 v3.3**, contains one unscored example and 400 scored items with short left context.

> **Context scope:** every scored item's `suffix_text` is empty. The leaderboard is a **left-context-only** comparison and does not evaluate Zenz v3.2's `U+EE07` right-context feature.

This is an independent community benchmark. It is not an official release of, or endorsed by, [AJIMEE-Bench](https://github.com/azooKey/AJIMEE-Bench).

## Highlights

- 400 scored items across contextual homophones, fixed collocations, specialist terms, compound boundaries, idioms, orthographic verbs, phrase segmentation, and predicate collocations.
- Exact Top-1 scoring against multiple accepted modern orthographic variants after Unicode NFC normalization.
- Complete predictions and per-item score details for 47 tested systems.
- Explicit model provenance: every local fine-tune, merge, reconstructed checkpoint, or in-house continuation is marked **⚠️ Unofficial / experimental**.
- A real desktop Google Japanese Input 3.34.6260.0 TSF run, not a Mozc proxy.

## Leaderboard

<!-- leaderboard:start -->
### Official systems (30)

| Rank | Model | Provenance | AFH-400 | Added 100 | Prior 300 | Correct/MiB |
|---:|---|---|---:|---:|---:|---:|
| 1 | [OpenAI 6.2 Astra (Low)](https://developers.openai.com/api/docs/models) | Official service · user-supplied run | **390/400 (97.50%)** ‡ | 100 | 290 | — |
| 2 | [Genmai 90M v2.1.2 (Core ML INT8)](https://huggingface.co/subdiox/genmai-90M/tree/v2.1.2-coreml) | Official upstream | **333/400 (83.25%)** | 93 | 240 | 3.42 (97.41 MiB) |
| 3 | [Mitsume v1 medium (FP16)](https://huggingface.co/sizumita/mitsume-v1-medium) | Official upstream | **280/400 (70.00%)** | 85 | 195 | 0.66 (422.46 MiB) |
| 4 | [Mitsume v1 medium (MLX INT4)](https://huggingface.co/sizumita/mitsume-v1-medium-mlx) | Official upstream | **265/400 (66.25%)** | 83 | 182 | 1.40 (189.60 MiB) |
| 5 | [Nagamochi v1 Stage 2 (Q5_K_M) + azooKey](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage2-gguf) | Official upstream | **235/400 (58.75%)** | 79 | 156 | 3.11 (75.67 MiB) |
| 6 | [Nagamochi v1 Stage 2 (Q5_K_M)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage2-gguf) | Official upstream | **233/400 (58.25%)** | 79 | 154 | 3.08 (75.67 MiB) |
| 7 | [Nagamochi v1 Stage 2 (BF16)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage2) | Official upstream | **233/400 (58.25%)** | 81 | 152 | 1.23 (190.08 MiB) |
| 8 | [Mitsume v1 small (MLX INT8)](https://huggingface.co/sizumita/mitsume-v1-small-mlx) | Official upstream | **220/400 (55.00%)** | 75 | 145 | 3.97 (55.43 MiB) |
| 9 | [Mitsume v1 small (FP16)](https://huggingface.co/sizumita/mitsume-v1-small) | Official upstream | **218/400 (54.50%)** | 76 | 142 | 2.61 (83.54 MiB) |
| 10 | [Zenz v2.5 medium (official BF16)](https://huggingface.co/Miwa-Keita/zenz-v2.5-medium) | Official upstream | **216/400 (54.00%)** | 77 | 139 | 0.37 (590.36 MiB) |
| 11 | [Mitsume v1 xsmall (FP16)](https://huggingface.co/sizumita/mitsume-v1-xsmall) | Official upstream | **201/400 (50.25%)** | 76 | 125 | 3.95 (50.87 MiB) |
| 12 | [Mitsume v1 xsmall (MLX INT8)](https://huggingface.co/sizumita/mitsume-v1-xsmall-mlx) | Official upstream | **200/400 (50.00%)** | 74 | 126 | 5.88 (34.00 MiB) |
| 13 | [Jinen v2 small official (Q5_K_M)](https://huggingface.co/togatogah/jinen-v2-small.gguf) † | Official upstream | **180/400 (45.00%)** | 68 | 112 | 2.33 (77.36 MiB) |
| 14 | [Nagamochi v1 Stage 1 (Q5_K_M) + azooKey](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage1-gguf) | Official upstream | **180/400 (45.00%)** | 76 | 104 | 2.38 (75.67 MiB) |
| 15 | [Nagamochi v1 Stage 1 (BF16)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage1) | Official upstream | **178/400 (44.50%)** | 76 | 102 | 0.94 (190.08 MiB) |
| 16 | [Nagamochi v1 Stage 1 (Q5_K_M)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage1-gguf) | Official upstream | **176/400 (44.00%)** | 76 | 100 | 2.33 (75.67 MiB) |
| 17 | [Zenz v3.1 small (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.1-small-gguf) | Official upstream | **172/400 (43.00%)** | 72 | 100 | 2.44 (70.45 MiB) |
| 18 | [Zenz v3.1 small (FP32)](https://huggingface.co/Miwa-Keita/zenz-v3.1-small) | Official upstream | **171/400 (42.75%)** | 72 | 99 | 0.99 (172.53 MiB) |
| 19 | [Sweet-Zenz v1.2 small (Q8_0)](https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-small-gguf) | Official upstream | **168/400 (42.00%)** | 72 | 96 | 1.78 (94.39 MiB) |
| 20 | [Mitsume v1 nano (FP16)](https://huggingface.co/sizumita/mitsume-v1-nano) | Official upstream | **164/400 (41.00%)** | 71 | 93 | 8.70 (18.85 MiB) |
| 21 | [Mitsume v1 nano (MLX INT8)](https://huggingface.co/sizumita/mitsume-v1-nano-mlx) | Official upstream | **160/400 (40.00%)** | 70 | 90 | 12.81 (12.49 MiB) |
| 22 | [Daifuku prototype v1 ctx256 (IQ4_XS)](https://huggingface.co/haruuuuu-1256/daifuku-prototype-v1) | Official upstream | **156/400 (39.00%)** | 65 | 91 | 3.52 (44.30 MiB) |
| 23 | [Zenz v3.2 small (BF16)](https://huggingface.co/Miwa-Keita/zenz-v3.2-small) | Official upstream | **153/400 (38.25%)** | 69 | 84 | 0.89 (172.53 MiB) |
| 24 | [Zenz v3.2 small (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.2-small-gguf) † | Official upstream | **152/400 (38.00%)** | 68 | 84 | 2.16 (70.45 MiB) |
| 25 | [Jinen v1 small (Q5_K_M)](https://huggingface.co/togatogah/jinen-v1-small.gguf) | Official upstream | **132/400 (33.00%)** | 61 | 71 | 1.56 (84.39 MiB) |
| 26 | [Zenz v3.5 xsmall (Q8_0)](https://huggingface.co/Miwa-Keita/zenz-v3.5-xsmall-gguf) | Official upstream | **125/400 (31.25%)** | 63 | 62 | 2.24 (55.71 MiB) |
| 27 | [Zenz v3.2 xsmall (BF16)](https://huggingface.co/Miwa-Keita/zenz-v3.2-xsmall) | Official upstream | **125/400 (31.25%)** | 67 | 58 | 2.91 (42.94 MiB) |
| 28 | [Zenz v3.2 xsmall (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.2-xsmall-gguf) | Official upstream | **123/400 (30.75%)** | 66 | 57 | 6.15 (20.00 MiB) |
| 29 | [Google 日本語入力 3.34.6260.0 (desktop TSF Top-1)](https://www.google.co.jp/ime/) | Official product | **118/400 (29.50%)** | 55 | 63 | — |
| 30 | [Sweet-Zenz v1.2 xsmall (Q8_0)](https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-xsmall-gguf) | Official upstream | **112/400 (28.00%)** | 63 | 49 | 4.56 (24.58 MiB) |

‡ Astra scored 100/100 on the added round. A review of the 10 misses found 3 reasonable alternatives to the answer key, 2 cases combining ambiguous context with an overlong answer, 3 cases where the correct term appeared inside an explanation, and 2 conversion errors. [Item review](methodology/METHODOLOGY.md#hosted-model-reference).

**Correct/MiB** divides the AFH-400 correct count by the published weight file size in MiB (1,048,576 bytes). Higher is better. This excludes the default dictionary for [Nagamochi + azooKey](methodology/METHODOLOGY.md#nagamochi-with-azookey) (30.78 MiB), the [Genmai](methodology/METHODOLOGY.md#genmai-90m-v212-core-ml-int8) dictionary (38.41 MiB), and the bundled dictionaries for [Mitsume](methodology/METHODOLOGY.md#mitsume-v1-protocol) (155.70–155.71 MiB). Mitsume labels describe the published weights.

<details>
<summary>Show all 47 systems, including unofficial / experimental entries</summary>

| Rank | Model | Provenance | AFH-400 | Added 100 | Prior 300 | Correct/MiB |
|---:|---|---|---:|---:|---:|---:|
| 1 | [OpenAI 6.2 Astra (Low)](https://developers.openai.com/api/docs/models) | Official service · user-supplied run | **390/400 (97.50%)** ‡ | 100 | 290 | — |
| 2 | [Genmai 90M v2.1.2 (Core ML INT8)](https://huggingface.co/subdiox/genmai-90M/tree/v2.1.2-coreml) | Official upstream | **333/400 (83.25%)** | 93 | 240 | 3.42 (97.41 MiB) |
| 3 | [Mitsume v1 medium (FP16)](https://huggingface.co/sizumita/mitsume-v1-medium) | Official upstream | **280/400 (70.00%)** | 85 | 195 | 0.66 (422.46 MiB) |
| 4 | [Mitsume v1 medium (MLX INT4)](https://huggingface.co/sizumita/mitsume-v1-medium-mlx) | Official upstream | **265/400 (66.25%)** | 83 | 182 | 1.40 (189.60 MiB) |
| 5 | [Nagamochi v1 Stage 2 (Q5_K_M) + azooKey](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage2-gguf) | Official upstream | **235/400 (58.75%)** | 79 | 156 | 3.11 (75.67 MiB) |
| 6 | [Nagamochi v1 Stage 2 (Q5_K_M)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage2-gguf) | Official upstream | **233/400 (58.25%)** | 79 | 154 | 3.08 (75.67 MiB) |
| 7 | [Nagamochi v1 Stage 2 (BF16)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage2) | Official upstream | **233/400 (58.25%)** | 81 | 152 | 1.23 (190.08 MiB) |
| 8 | Zenz v2.5 medium α0.5 merge (Q5_K_M) | ⚠️ **Unofficial** | **222/400 (55.50%)** | 79 | 143 | — |
| 9 | [Mitsume v1 small (MLX INT8)](https://huggingface.co/sizumita/mitsume-v1-small-mlx) | Official upstream | **220/400 (55.00%)** | 75 | 145 | 3.97 (55.43 MiB) |
| 10 | [Mitsume v1 small (FP16)](https://huggingface.co/sizumita/mitsume-v1-small) | Official upstream | **218/400 (54.50%)** | 76 | 142 | 2.61 (83.54 MiB) |
| 11 | [Zenz v2.5 medium (official BF16)](https://huggingface.co/Miwa-Keita/zenz-v2.5-medium) | Official upstream | **216/400 (54.00%)** | 77 | 139 | 0.37 (590.36 MiB) |
| 12 | [Mitsume v1 xsmall (FP16)](https://huggingface.co/sizumita/mitsume-v1-xsmall) | Official upstream | **201/400 (50.25%)** | 76 | 125 | 3.95 (50.87 MiB) |
| 13 | [Mitsume v1 xsmall (MLX INT8)](https://huggingface.co/sizumita/mitsume-v1-xsmall-mlx) | Official upstream | **200/400 (50.00%)** | 74 | 126 | 5.88 (34.00 MiB) |
| 14 | [Jinen v2 small official (Q5_K_M)](https://huggingface.co/togatogah/jinen-v2-small.gguf) † | Official upstream | **180/400 (45.00%)** | 68 | 112 | 2.33 (77.36 MiB) |
| 15 | [Nagamochi v1 Stage 1 (Q5_K_M) + azooKey](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage1-gguf) | Official upstream | **180/400 (45.00%)** | 76 | 104 | 2.38 (75.67 MiB) |
| 16 | [Nagamochi v1 Stage 1 (BF16)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage1) | Official upstream | **178/400 (44.50%)** | 76 | 102 | 0.94 (190.08 MiB) |
| 17 | Zenz v3.1 Aozora last2 cp100 α0.5 (Q5) | ⚠️ **Unofficial** | **177/400 (44.25%)** | 71 | 106 | — |
| 18 | [Nagamochi v1 Stage 1 (Q5_K_M)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage1-gguf) | Official upstream | **176/400 (44.00%)** | 76 | 100 | 2.33 (75.67 MiB) |
| 19 | [Zenz v3.1 small (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.1-small-gguf) | Official upstream | **172/400 (43.00%)** | 72 | 100 | 2.44 (70.45 MiB) |
| 20 | Zenz v3.1 Aozora last2 cp100 α0.75 (Q5) | ⚠️ **Unofficial** | **172/400 (43.00%)** | 72 | 100 | — |
| 21 | [Zenz v3.1 small (FP32)](https://huggingface.co/Miwa-Keita/zenz-v3.1-small) | Official upstream | **171/400 (42.75%)** | 72 | 99 | 0.99 (172.53 MiB) |
| 22 | Zenz v3.1 Aozora ctx64 full cp100 (Q5) | ⚠️ **Unofficial** | **169/400 (42.25%)** | 71 | 98 | — |
| 23 | [Sweet-Zenz v1.2 small (Q8_0)](https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-small-gguf) | Official upstream | **168/400 (42.00%)** | 72 | 96 | 1.78 (94.39 MiB) |
| 24 | [Mitsume v1 nano (FP16)](https://huggingface.co/sizumita/mitsume-v1-nano) | Official upstream | **164/400 (41.00%)** | 71 | 93 | 8.70 (18.85 MiB) |
| 25 | [Mitsume v1 nano (MLX INT8)](https://huggingface.co/sizumita/mitsume-v1-nano-mlx) | Official upstream | **160/400 (40.00%)** | 70 | 90 | 12.81 (12.49 MiB) |
| 26 | Zenz 3.2+ anime/dictionary v2 α0.75 (Q5_K_M) | ⚠️ **Unofficial** | **158/400 (39.50%)** | 69 | 89 | — |
| 27 | [Daifuku prototype v1 ctx256 (IQ4_XS)](https://huggingface.co/haruuuuu-1256/daifuku-prototype-v1) | Official upstream | **156/400 (39.00%)** | 65 | 91 | 3.52 (44.30 MiB) |
| 28 | Zenz v3.2 reconstructed ctx64 cp75 (Q5) | ⚠️ **Unofficial** | **154/400 (38.50%)** | 70 | 84 | — |
| 29 | Zenz v3.2 hard cp20 α0.75 (Q5) | ⚠️ **Unofficial** | **153/400 (38.25%)** | 69 | 84 | — |
| 30 | Zenz v3.2 hard cp20 (Q5) | ⚠️ **Unofficial** | **153/400 (38.25%)** | 70 | 83 | — |
| 31 | [Zenz v3.2 small (BF16)](https://huggingface.co/Miwa-Keita/zenz-v3.2-small) | Official upstream | **153/400 (38.25%)** | 69 | 84 | 0.89 (172.53 MiB) |
| 32 | [Zenz v3.2 small (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.2-small-gguf) † | Official upstream | **152/400 (38.00%)** | 68 | 84 | 2.16 (70.45 MiB) |
| 33 | Zenz v3.2 hard cp20 α0.5 (Q5) | ⚠️ **Unofficial** | **150/400 (37.50%)** | 67 | 83 | — |
| 34 | Zenz v3.2 hard cp20 F32 merge (Q5) | ⚠️ **Unofficial** | **150/400 (37.50%)** | 68 | 82 | — |
| 35 | Zenz v3.2 hard cp20 α0.875 (Q5) | ⚠️ **Unofficial** | **149/400 (37.25%)** | 67 | 82 | — |
| 36 | Jinen v7 cp1750 (Q5_K_M) | ⚠️ **Unofficial** | **148/400 (37.00%)** | 66 | 82 | — |
| 37 | Jinen safe α0.75 (Q5_K_M) | ⚠️ **Unofficial** | **147/400 (36.75%)** | 64 | 83 | — |
| 38 | Jinen safe α0.50 (Q5_K_M) | ⚠️ **Unofficial** | **141/400 (35.25%)** | 61 | 80 | — |
| 39 | Jinen safe α0.25 (Q5_K_M) | ⚠️ **Unofficial** | **137/400 (34.25%)** | 61 | 76 | — |
| 40 | [Jinen v1 small (Q5_K_M)](https://huggingface.co/togatogah/jinen-v1-small.gguf) | Official upstream | **132/400 (33.00%)** | 61 | 71 | 1.56 (84.39 MiB) |
| 41 | [Zenz v3.5 xsmall (Q8_0)](https://huggingface.co/Miwa-Keita/zenz-v3.5-xsmall-gguf) | Official upstream | **125/400 (31.25%)** | 63 | 62 | 2.24 (55.71 MiB) |
| 42 | [Zenz v3.2 xsmall (BF16)](https://huggingface.co/Miwa-Keita/zenz-v3.2-xsmall) | Official upstream | **125/400 (31.25%)** | 67 | 58 | 2.91 (42.94 MiB) |
| 43 | [Zenz v3.2 xsmall (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.2-xsmall-gguf) | Official upstream | **123/400 (30.75%)** | 66 | 57 | 6.15 (20.00 MiB) |
| 44 | [Google 日本語入力 3.34.6260.0 (desktop TSF Top-1)](https://www.google.co.jp/ime/) | Official product | **118/400 (29.50%)** | 55 | 63 | — |
| 45 | [Sweet-Zenz v1.2 xsmall (Q8_0)](https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-xsmall-gguf) | Official upstream | **112/400 (28.00%)** | 63 | 49 | 4.56 (24.58 MiB) |
| 46 | Shion v4.4 (FP32 greedy) † | ⚠️ **Unofficial** | **96/400 (24.00%)** | 60 | 36 | — |
| 47 | Shion v4.4 (INT8 greedy) | ⚠️ **Unofficial** | **94/400 (23.50%)** | 57 | 37 | — |

</details>
<!-- leaderboard:end -->

![Top-1 accuracy vs. model weight size](results/AFH-400-en.png)

**Official** describes artifact provenance only. Upstream authors did not submit or endorse these scores. **⚠️ Unofficial** entries are local experimental artifacts; see [`results/models.json`](results/models.json) for an itemized provenance statement. Hosted-model results use the model labels and reasoning settings supplied by the benchmark owner. The repository preserves the raw responses, their hashes, and any syntax repairs recorded during import. † marks the three equally weighted reference families used for aggregate calibration of the added 100 items.

## Use the dataset

Files:

- [`data/questions.jsonl`](data/questions.jsonl): public input, 400 rows.
- [`data/answer_key.jsonl`](data/answer_key.jsonl): canonical and accepted outputs.
- [`data/master.jsonl`](data/master.jsonl): full item metadata and rationales.
- [`prompts/one_shot_prompt.txt`](prompts/one_shot_prompt.txt): ready-to-paste LLM evaluation prompt.
- [`results/leaderboard.json`](results/leaderboard.json) and [`results/leaderboard.csv`](results/leaderboard.csv): machine-readable leaderboard.
- [`results/runs/`](results/runs): predictions, scores, and per-item details for all 47 systems.
- [`methodology/release_manifest.json`](methodology/release_manifest.json): release hashes and public artifact map.
- [`methodology/google_run_manifest.json`](methodology/google_run_manifest.json): sanitized desktop Google IME protocol record.
- [`results/runs/wanxiang_zenz32_depth15_hardmine_v2_alpha075_q5/run_manifest.json`](results/runs/wanxiang_zenz32_depth15_hardmine_v2_alpha075_q5/run_manifest.json): sanitized Wanxiang-deployed Zenz artifact identity and inference protocol.

Prediction JSONL must contain exactly one row per item in order:

```json
{"id":"AFH-001","prediction":"公演"}
```

Score it with Python 3.10+ and no third-party dependency:

```bash
python tools/evaluate.py path/to/predictions.jsonl
```

## Scoring and audit

The primary score is NFC-normalized exact Top-1 match against any accepted output. Ties are ordered by micro character error rate. During final anonymous audit, legitimate spellings were added consistently across models; 19 underdetermined prompts were repaired and five residual edge cases were replaced. Every changed item was inferred again for every tested system before final rescoring. The v3.3 answer-key-only patch added four dictionary-attested variants revealed by the two new submissions and rescored all 26 saved prediction sets; no question text changed.

The added 100-item round used Zenz, Jinen, and Shion with equal family weight for aggregate difficulty calibration. It is therefore not a fully unseen holdout for those three references. The other 44 systems, including Google Japanese Input, were not used for selection. See [`methodology/METHODOLOGY.md`](methodology/METHODOLOGY.md) for the complete disclosure.

## Integrity

- Questions SHA-256: `d1a16c3584ba5d5ddebd95f6f86070b59dcc51457983fe47445de92ef579ed48`
- Answer key SHA-256: `ef313e41f3911b2f250b5c1051400739a6ca8c7e4d759169f63ad6cb8d6a1abc`
- Release: `AFH-400 v3.3`

Run `python tools/validate_repository.py` to verify the full public snapshot.
