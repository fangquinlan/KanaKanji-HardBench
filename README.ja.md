# KanaKanji HardBench

[English](README.md) · [简体中文](README.zh-CN.md) · **日本語**

KanaKanji HardBench は、日本語のかな漢字変換モデルおよびデスクトップ IME を対象とする、高難度かつ表記揺れを考慮したベンチマーク／再現可能なリーダーボードです。現行版 **AFH-400 v3.3** は、採点対象外の例題 1 問と、短い左文脈を持つ採点対象 400 問で構成されます。

> **文脈の範囲:** 採点対象の `suffix_text` はすべて空です。このリーダーボードは**左文脈のみ**の比較であり、Zenz v3.2 の `U+EE07` 右文脈機能は評価していません。

本ベンチマークは独立したコミュニティー版です。[AJIMEE-Bench](https://github.com/azooKey/AJIMEE-Bench) の公式リリースではなく、同プロジェクトによる承認を受けたものでもありません。

## 特長

- 文脈依存同音語、定型連語、専門用語、複合語境界、慣用句、動詞表記、文節分割、述語連語を含む 400 問。
- Unicode NFC 正規化後、事前登録された複数の現代表記に対して Top-1 完全一致で採点。
- 47 システムの予測全文と項目別採点結果を公開。
- 出所を明示し、ローカル微調整、マージ、再構成 checkpoint、内部継続学習モデルはすべて **⚠️ 非公式／実験版** と表示。
- Mozc による代用ではなく、Google 日本語入力 3.34.6260.0 の実際の Windows TSF プロファイルを使用。

## リーダーボード

<!-- leaderboard:start -->
### 公式システム（30）

| 順位 | モデル | 出所 | AFH-400 | 追加100問 | 従来300問 | 正答数/MiB |
|---:|---|---|---:|---:|---:|---:|
| 1 | [OpenAI 6.2 Astra (Low)](https://developers.openai.com/api/docs/models) | 公式サービス・ユーザー提供結果 | **390/400 (97.50%)** ‡ | 100 | 290 | — |
| 2 | [Genmai 90M v2.1.2 (Core ML INT8)](https://huggingface.co/subdiox/genmai-90M/tree/v2.1.2-coreml) | 公式上流版 | **333/400 (83.25%)** | 93 | 240 | 3.42 (97.41 MiB) |
| 3 | [Mitsume v1 medium (FP16)](https://huggingface.co/sizumita/mitsume-v1-medium) | 公式上流版 | **280/400 (70.00%)** | 85 | 195 | 0.66 (422.46 MiB) |
| 4 | [Mitsume v1 medium (MLX INT4)](https://huggingface.co/sizumita/mitsume-v1-medium-mlx) | 公式上流版 | **265/400 (66.25%)** | 83 | 182 | 1.40 (189.60 MiB) |
| 5 | [Nagamochi v1 Stage 2 (Q5_K_M) + azooKey](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage2-gguf) | 公式上流版 | **235/400 (58.75%)** | 79 | 156 | 3.11 (75.67 MiB) |
| 6 | [Nagamochi v1 Stage 2 (Q5_K_M)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage2-gguf) | 公式上流版 | **233/400 (58.25%)** | 79 | 154 | 3.08 (75.67 MiB) |
| 7 | [Nagamochi v1 Stage 2 (BF16)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage2) | 公式上流版 | **233/400 (58.25%)** | 81 | 152 | 1.23 (190.08 MiB) |
| 8 | [Mitsume v1 small (MLX INT8)](https://huggingface.co/sizumita/mitsume-v1-small-mlx) | 公式上流版 | **220/400 (55.00%)** | 75 | 145 | 3.97 (55.43 MiB) |
| 9 | [Mitsume v1 small (FP16)](https://huggingface.co/sizumita/mitsume-v1-small) | 公式上流版 | **218/400 (54.50%)** | 76 | 142 | 2.61 (83.54 MiB) |
| 10 | [Zenz v2.5 medium (official BF16)](https://huggingface.co/Miwa-Keita/zenz-v2.5-medium) | 公式上流版 | **216/400 (54.00%)** | 77 | 139 | 0.37 (590.36 MiB) |
| 11 | [Mitsume v1 xsmall (FP16)](https://huggingface.co/sizumita/mitsume-v1-xsmall) | 公式上流版 | **201/400 (50.25%)** | 76 | 125 | 3.95 (50.87 MiB) |
| 12 | [Mitsume v1 xsmall (MLX INT8)](https://huggingface.co/sizumita/mitsume-v1-xsmall-mlx) | 公式上流版 | **200/400 (50.00%)** | 74 | 126 | 5.88 (34.00 MiB) |
| 13 | [Jinen v2 small official (Q5_K_M)](https://huggingface.co/togatogah/jinen-v2-small.gguf) † | 公式上流版 | **180/400 (45.00%)** | 68 | 112 | 2.33 (77.36 MiB) |
| 14 | [Nagamochi v1 Stage 1 (Q5_K_M) + azooKey](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage1-gguf) | 公式上流版 | **180/400 (45.00%)** | 76 | 104 | 2.38 (75.67 MiB) |
| 15 | [Nagamochi v1 Stage 1 (BF16)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage1) | 公式上流版 | **178/400 (44.50%)** | 76 | 102 | 0.94 (190.08 MiB) |
| 16 | [Nagamochi v1 Stage 1 (Q5_K_M)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage1-gguf) | 公式上流版 | **176/400 (44.00%)** | 76 | 100 | 2.33 (75.67 MiB) |
| 17 | [Zenz v3.1 small (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.1-small-gguf) | 公式上流版 | **172/400 (43.00%)** | 72 | 100 | 2.44 (70.45 MiB) |
| 18 | [Zenz v3.1 small (FP32)](https://huggingface.co/Miwa-Keita/zenz-v3.1-small) | 公式上流版 | **171/400 (42.75%)** | 72 | 99 | 0.99 (172.53 MiB) |
| 19 | [Sweet-Zenz v1.2 small (Q8_0)](https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-small-gguf) | 公式上流版 | **168/400 (42.00%)** | 72 | 96 | 1.78 (94.39 MiB) |
| 20 | [Mitsume v1 nano (FP16)](https://huggingface.co/sizumita/mitsume-v1-nano) | 公式上流版 | **164/400 (41.00%)** | 71 | 93 | 8.70 (18.85 MiB) |
| 21 | [Mitsume v1 nano (MLX INT8)](https://huggingface.co/sizumita/mitsume-v1-nano-mlx) | 公式上流版 | **160/400 (40.00%)** | 70 | 90 | 12.81 (12.49 MiB) |
| 22 | [Daifuku prototype v1 ctx256 (IQ4_XS)](https://huggingface.co/haruuuuu-1256/daifuku-prototype-v1) | 公式上流版 | **156/400 (39.00%)** | 65 | 91 | 3.52 (44.30 MiB) |
| 23 | [Zenz v3.2 small (BF16)](https://huggingface.co/Miwa-Keita/zenz-v3.2-small) | 公式上流版 | **153/400 (38.25%)** | 69 | 84 | 0.89 (172.53 MiB) |
| 24 | [Zenz v3.2 small (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.2-small-gguf) † | 公式上流版 | **152/400 (38.00%)** | 68 | 84 | 2.16 (70.45 MiB) |
| 25 | [Jinen v1 small (Q5_K_M)](https://huggingface.co/togatogah/jinen-v1-small.gguf) | 公式上流版 | **132/400 (33.00%)** | 61 | 71 | 1.56 (84.39 MiB) |
| 26 | [Zenz v3.5 xsmall (Q8_0)](https://huggingface.co/Miwa-Keita/zenz-v3.5-xsmall-gguf) | 公式上流版 | **125/400 (31.25%)** | 63 | 62 | 2.24 (55.71 MiB) |
| 27 | [Zenz v3.2 xsmall (BF16)](https://huggingface.co/Miwa-Keita/zenz-v3.2-xsmall) | 公式上流版 | **125/400 (31.25%)** | 67 | 58 | 2.91 (42.94 MiB) |
| 28 | [Zenz v3.2 xsmall (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.2-xsmall-gguf) | 公式上流版 | **123/400 (30.75%)** | 66 | 57 | 6.15 (20.00 MiB) |
| 29 | [Google 日本語入力 3.34.6260.0 (desktop TSF Top-1)](https://www.google.co.jp/ime/) | 公式製品 | **118/400 (29.50%)** | 55 | 63 | — |
| 30 | [Sweet-Zenz v1.2 xsmall (Q8_0)](https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-xsmall-gguf) | 公式上流版 | **112/400 (28.00%)** | 63 | 49 | 4.56 (24.58 MiB) |

‡ Astra は追加 100 問で満点でした。失点した 10 問を見直すと、文脈に合う別解が 3 問、文脈の曖昧さと説明文の混入が重なったものが 2 問、正解に説明を添えたものが 3 問、変換自体を誤ったものが 2 問でした。[項目別の確認結果](methodology/METHODOLOGY.md#hosted-model-reference)

**正答数/MiB** は、AFH-400 の正答数を公開された重みファイルのサイズ（1 MiB = 1,048,576 バイト）で割った値で、高いほど効率的です。[Nagamochi + azooKey](methodology/METHODOLOGY.md#nagamochi-with-azookey) の標準辞書（30.78 MiB）、[Genmai](methodology/METHODOLOGY.md#genmai-90m-v212-core-ml-int8) の辞書（38.41 MiB）、[Mitsume](methodology/METHODOLOGY.md#mitsume-v1-protocol) の同梱辞書（155.70–155.71 MiB）は含めません。Mitsume の表記は配布時の重み形式を示します。

<details>
<summary>全 47 システム（非公式・実験版を含む）を表示</summary>

| 順位 | モデル | 出所 | AFH-400 | 追加100問 | 従来300問 | 正答数/MiB |
|---:|---|---|---:|---:|---:|---:|
| 1 | [OpenAI 6.2 Astra (Low)](https://developers.openai.com/api/docs/models) | 公式サービス・ユーザー提供結果 | **390/400 (97.50%)** ‡ | 100 | 290 | — |
| 2 | [Genmai 90M v2.1.2 (Core ML INT8)](https://huggingface.co/subdiox/genmai-90M/tree/v2.1.2-coreml) | 公式上流版 | **333/400 (83.25%)** | 93 | 240 | 3.42 (97.41 MiB) |
| 3 | [Mitsume v1 medium (FP16)](https://huggingface.co/sizumita/mitsume-v1-medium) | 公式上流版 | **280/400 (70.00%)** | 85 | 195 | 0.66 (422.46 MiB) |
| 4 | [Mitsume v1 medium (MLX INT4)](https://huggingface.co/sizumita/mitsume-v1-medium-mlx) | 公式上流版 | **265/400 (66.25%)** | 83 | 182 | 1.40 (189.60 MiB) |
| 5 | [Nagamochi v1 Stage 2 (Q5_K_M) + azooKey](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage2-gguf) | 公式上流版 | **235/400 (58.75%)** | 79 | 156 | 3.11 (75.67 MiB) |
| 6 | [Nagamochi v1 Stage 2 (Q5_K_M)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage2-gguf) | 公式上流版 | **233/400 (58.25%)** | 79 | 154 | 3.08 (75.67 MiB) |
| 7 | [Nagamochi v1 Stage 2 (BF16)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage2) | 公式上流版 | **233/400 (58.25%)** | 81 | 152 | 1.23 (190.08 MiB) |
| 8 | Zenz v2.5 medium α0.5 merge (Q5_K_M) | ⚠️ **非公式** | **222/400 (55.50%)** | 79 | 143 | — |
| 9 | [Mitsume v1 small (MLX INT8)](https://huggingface.co/sizumita/mitsume-v1-small-mlx) | 公式上流版 | **220/400 (55.00%)** | 75 | 145 | 3.97 (55.43 MiB) |
| 10 | [Mitsume v1 small (FP16)](https://huggingface.co/sizumita/mitsume-v1-small) | 公式上流版 | **218/400 (54.50%)** | 76 | 142 | 2.61 (83.54 MiB) |
| 11 | [Zenz v2.5 medium (official BF16)](https://huggingface.co/Miwa-Keita/zenz-v2.5-medium) | 公式上流版 | **216/400 (54.00%)** | 77 | 139 | 0.37 (590.36 MiB) |
| 12 | [Mitsume v1 xsmall (FP16)](https://huggingface.co/sizumita/mitsume-v1-xsmall) | 公式上流版 | **201/400 (50.25%)** | 76 | 125 | 3.95 (50.87 MiB) |
| 13 | [Mitsume v1 xsmall (MLX INT8)](https://huggingface.co/sizumita/mitsume-v1-xsmall-mlx) | 公式上流版 | **200/400 (50.00%)** | 74 | 126 | 5.88 (34.00 MiB) |
| 14 | [Jinen v2 small official (Q5_K_M)](https://huggingface.co/togatogah/jinen-v2-small.gguf) † | 公式上流版 | **180/400 (45.00%)** | 68 | 112 | 2.33 (77.36 MiB) |
| 15 | [Nagamochi v1 Stage 1 (Q5_K_M) + azooKey](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage1-gguf) | 公式上流版 | **180/400 (45.00%)** | 76 | 104 | 2.38 (75.67 MiB) |
| 16 | [Nagamochi v1 Stage 1 (BF16)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage1) | 公式上流版 | **178/400 (44.50%)** | 76 | 102 | 0.94 (190.08 MiB) |
| 17 | Zenz v3.1 Aozora last2 cp100 α0.5 (Q5) | ⚠️ **非公式** | **177/400 (44.25%)** | 71 | 106 | — |
| 18 | [Nagamochi v1 Stage 1 (Q5_K_M)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage1-gguf) | 公式上流版 | **176/400 (44.00%)** | 76 | 100 | 2.33 (75.67 MiB) |
| 19 | [Zenz v3.1 small (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.1-small-gguf) | 公式上流版 | **172/400 (43.00%)** | 72 | 100 | 2.44 (70.45 MiB) |
| 20 | Zenz v3.1 Aozora last2 cp100 α0.75 (Q5) | ⚠️ **非公式** | **172/400 (43.00%)** | 72 | 100 | — |
| 21 | [Zenz v3.1 small (FP32)](https://huggingface.co/Miwa-Keita/zenz-v3.1-small) | 公式上流版 | **171/400 (42.75%)** | 72 | 99 | 0.99 (172.53 MiB) |
| 22 | Zenz v3.1 Aozora ctx64 full cp100 (Q5) | ⚠️ **非公式** | **169/400 (42.25%)** | 71 | 98 | — |
| 23 | [Sweet-Zenz v1.2 small (Q8_0)](https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-small-gguf) | 公式上流版 | **168/400 (42.00%)** | 72 | 96 | 1.78 (94.39 MiB) |
| 24 | [Mitsume v1 nano (FP16)](https://huggingface.co/sizumita/mitsume-v1-nano) | 公式上流版 | **164/400 (41.00%)** | 71 | 93 | 8.70 (18.85 MiB) |
| 25 | [Mitsume v1 nano (MLX INT8)](https://huggingface.co/sizumita/mitsume-v1-nano-mlx) | 公式上流版 | **160/400 (40.00%)** | 70 | 90 | 12.81 (12.49 MiB) |
| 26 | Zenz 3.2+ anime/dictionary v2 α0.75 (Q5_K_M) | ⚠️ **非公式** | **158/400 (39.50%)** | 69 | 89 | — |
| 27 | [Daifuku prototype v1 ctx256 (IQ4_XS)](https://huggingface.co/haruuuuu-1256/daifuku-prototype-v1) | 公式上流版 | **156/400 (39.00%)** | 65 | 91 | 3.52 (44.30 MiB) |
| 28 | Zenz v3.2 reconstructed ctx64 cp75 (Q5) | ⚠️ **非公式** | **154/400 (38.50%)** | 70 | 84 | — |
| 29 | Zenz v3.2 hard cp20 α0.75 (Q5) | ⚠️ **非公式** | **153/400 (38.25%)** | 69 | 84 | — |
| 30 | Zenz v3.2 hard cp20 (Q5) | ⚠️ **非公式** | **153/400 (38.25%)** | 70 | 83 | — |
| 31 | [Zenz v3.2 small (BF16)](https://huggingface.co/Miwa-Keita/zenz-v3.2-small) | 公式上流版 | **153/400 (38.25%)** | 69 | 84 | 0.89 (172.53 MiB) |
| 32 | [Zenz v3.2 small (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.2-small-gguf) † | 公式上流版 | **152/400 (38.00%)** | 68 | 84 | 2.16 (70.45 MiB) |
| 33 | Zenz v3.2 hard cp20 α0.5 (Q5) | ⚠️ **非公式** | **150/400 (37.50%)** | 67 | 83 | — |
| 34 | Zenz v3.2 hard cp20 F32 merge (Q5) | ⚠️ **非公式** | **150/400 (37.50%)** | 68 | 82 | — |
| 35 | Zenz v3.2 hard cp20 α0.875 (Q5) | ⚠️ **非公式** | **149/400 (37.25%)** | 67 | 82 | — |
| 36 | Jinen v7 cp1750 (Q5_K_M) | ⚠️ **非公式** | **148/400 (37.00%)** | 66 | 82 | — |
| 37 | Jinen safe α0.75 (Q5_K_M) | ⚠️ **非公式** | **147/400 (36.75%)** | 64 | 83 | — |
| 38 | Jinen safe α0.50 (Q5_K_M) | ⚠️ **非公式** | **141/400 (35.25%)** | 61 | 80 | — |
| 39 | Jinen safe α0.25 (Q5_K_M) | ⚠️ **非公式** | **137/400 (34.25%)** | 61 | 76 | — |
| 40 | [Jinen v1 small (Q5_K_M)](https://huggingface.co/togatogah/jinen-v1-small.gguf) | 公式上流版 | **132/400 (33.00%)** | 61 | 71 | 1.56 (84.39 MiB) |
| 41 | [Zenz v3.5 xsmall (Q8_0)](https://huggingface.co/Miwa-Keita/zenz-v3.5-xsmall-gguf) | 公式上流版 | **125/400 (31.25%)** | 63 | 62 | 2.24 (55.71 MiB) |
| 42 | [Zenz v3.2 xsmall (BF16)](https://huggingface.co/Miwa-Keita/zenz-v3.2-xsmall) | 公式上流版 | **125/400 (31.25%)** | 67 | 58 | 2.91 (42.94 MiB) |
| 43 | [Zenz v3.2 xsmall (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.2-xsmall-gguf) | 公式上流版 | **123/400 (30.75%)** | 66 | 57 | 6.15 (20.00 MiB) |
| 44 | [Google 日本語入力 3.34.6260.0 (desktop TSF Top-1)](https://www.google.co.jp/ime/) | 公式製品 | **118/400 (29.50%)** | 55 | 63 | — |
| 45 | [Sweet-Zenz v1.2 xsmall (Q8_0)](https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-xsmall-gguf) | 公式上流版 | **112/400 (28.00%)** | 63 | 49 | 4.56 (24.58 MiB) |
| 46 | Shion v4.4 (FP32 greedy) † | ⚠️ **非公式** | **96/400 (24.00%)** | 60 | 36 | — |
| 47 | Shion v4.4 (INT8 greedy) | ⚠️ **非公式** | **94/400 (23.50%)** | 57 | 37 | — |

</details>
<!-- leaderboard:end -->

![Top-1 正答率とモデルの重みサイズ](results/AFH-400-en.png)

「公式」はテストしたモデルファイルまたはサービスの出所だけを表し、上流作者によるスコアの提出・検証・承認を意味しません。**⚠️ 非公式**はローカル実験成果物です。項目別の説明は [`results/models.json`](results/models.json) を参照してください。ホスト型モデルの名称・推論設定・出力はベンチマーク所有者が提供したものです。元の回答、ハッシュ、取り込み時の構文修正の記録を保存しています。† は追加 100 問の総合難易度調整で等しく参照した 3 モデルファミリーを示します。

## データセットの利用

- [`data/questions.jsonl`](data/questions.jsonl)：公開問題 400 問。
- [`data/answer_key.jsonl`](data/answer_key.jsonl)：正規解と許容表記。
- [`data/master.jsonl`](data/master.jsonl)：項目メタデータおよび根拠。
- [`prompts/one_shot_prompt.txt`](prompts/one_shot_prompt.txt)：LLM にそのまま渡せる一括評価プロンプト。
- [`results/leaderboard.json`](results/leaderboard.json) / [`results/leaderboard.csv`](results/leaderboard.csv)：機械可読リーダーボード。
- [`results/runs/`](results/runs)：47 システムの予測・得点・項目別結果。
- [`methodology/release_manifest.json`](methodology/release_manifest.json)：リリースハッシュと公開ファイル対応表。
- [`methodology/google_run_manifest.json`](methodology/google_run_manifest.json)：ローカルパスを除いたデスクトップ Google IME 実行記録。
- [`results/runs/wanxiang_zenz32_depth15_hardmine_v2_alpha075_q5/run_manifest.json`](results/runs/wanxiang_zenz32_depth15_hardmine_v2_alpha075_q5/run_manifest.json)：ローカルパスを除いた万象配備 Zenz のモデル識別情報と推論条件。

予測 JSONL は、次の形式で 400 行を問題順に格納します。

```json
{"id":"AFH-001","prediction":"公演"}
```

Python 3.10 以上で採点できます。外部パッケージは不要です。

```bash
python tools/evaluate.py path/to/predictions.jsonl
```

## 採点と監査

主指標は、NFC 正規化後の許容解いずれかとの Top-1 完全一致です。同点の場合のみ micro-CER で順位を決めます。最終匿名監査では妥当な表記揺れを全モデルに同じ基準で追加し、限定不足の 19 問を修正、残った境界事例 5 問を置換しました。変更された問題は全システムで再推論した後、同じ最終キーで再採点しています。v3.3 は正解キーのみのパッチで、新規 2 提出から判明した辞書根拠のある表記揺れ 4 件を追加し、保存済み予測 26 件を一括再採点しました。問題文は変更していません。

追加 100 問は Zenz・Jinen・Shion の 3 ファミリーを等価に扱って総合難易度を調整したため、この 3 参照モデルに対する完全未見 holdout ではありません。他の 44 システム（Google 日本語入力を含む）は問題選択に使っていません。詳細は [`methodology/METHODOLOGY.md`](methodology/METHODOLOGY.md) を参照してください。

## 完全性

- 問題 SHA-256：`d1a16c3584ba5d5ddebd95f6f86070b59dcc51457983fe47445de92ef579ed48`
- 正解キー SHA-256：`ef313e41f3911b2f250b5c1051400739a6ca8c7e4d759169f63ad6cb8d6a1abc`
- リリース：`AFH-400 v3.3`

`python tools/validate_repository.py` で公開スナップショット全体を検証できます。
