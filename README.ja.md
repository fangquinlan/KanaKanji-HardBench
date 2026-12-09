# KanaKanji HardBench

[English](README.md) · [简体中文](README.zh-CN.md) · **日本語**

KanaKanji HardBench は、日本語のかな漢字変換モデルおよびデスクトップ IME を対象とする、高難度かつ表記揺れを考慮したベンチマーク／再現可能なリーダーボードです。現行版 **AFH-400 v3.3** は、採点対象外の例題 1 問と、短い左文脈を持つ採点対象 400 問で構成されます。

> **文脈の範囲:** 採点対象の `suffix_text` はすべて空です。このリーダーボードは**左文脈のみ**の比較であり、Zenz v3.2 の `U+EE07` 右文脈機能は評価していません。

本ベンチマークは独立したコミュニティー版です。[AJIMEE-Bench](https://github.com/azooKey/AJIMEE-Bench) の公式リリースではなく、同プロジェクトによる承認を受けたものでもありません。

## 特長

- 文脈依存同音語、定型連語、専門用語、複合語境界、慣用句、動詞表記、文節分割、述語連語を含む 400 問。
- Unicode NFC 正規化後、事前登録された複数の現代表記に対して Top-1 完全一致で採点。
- 32 システムの予測全文と項目別採点結果を公開。
- 出所を明示し、ローカル微調整、マージ、再構成 checkpoint、内部継続学習モデルはすべて **⚠️ 非公式／実験版** と表示。
- Mozc による代用ではなく、Google 日本語入力 3.34.6260.0 の実際の Windows TSF プロファイルを使用。

## リーダーボード

<!-- leaderboard:start -->
### 公式システム（15）

| 順位 | モデル | 出所 | AFH-400 | 追加100問 | 従来300問 | 正答数/MiB |
|---:|---|---|---:|---:|---:|---:|
| 1 | [OpenAI 6.2 Astra (Low)](https://developers.openai.com/api/docs/models) | 公式サービス・ユーザー提供結果 | **390/400 (97.5%)** | 100 | 290 | — |
| 2 | [Gemini Neon (High)](https://ai.google.dev/gemini-api/docs/models) | 公式サービス・ユーザー提供結果 | **388/400 (97.0%)** | 100 | 288 | — |
| 3 | [Gemini 3.1 Pro (High)](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-1-pro/) | 公式サービス・ユーザー提供結果 | **384/400 (96.0%)** | 100 | 284 | — |
| 4 | [Gemini 3.7 Flash (High)](https://ai.google.dev/gemini-api/docs/models) | 公式サービス・ユーザー提供結果 | **382/400 (95.5%)** | 99 | 283 | — |
| 5 | [Nagamochi v1 Stage 2 (Q5_K_M)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage2-gguf) | 公式上流版 | **233/400 (58.2%)** | 79 | 154 | 3.08 (75.67 MiB) |
| 6 | [Nagamochi v1 Stage 2 (BF16)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage2) | 公式上流版 | **233/400 (58.2%)** | 81 | 152 | 1.23 (190.08 MiB) |
| 7 | [Zenz v2.5 medium (official BF16)](https://huggingface.co/Miwa-Keita/zenz-v2.5-medium) | 公式上流版 | **216/400 (54.0%)** | 77 | 139 | 0.37 (590.36 MiB) |
| 8 | [Jinen v2 small official (Q5_K_M)](https://huggingface.co/togatogah/jinen-v2-small.gguf) † | 公式上流版 | **180/400 (45.0%)** | 68 | 112 | 2.33 (77.36 MiB) |
| 9 | [Nagamochi v1 Stage 1 (BF16)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage1) | 公式上流版 | **178/400 (44.5%)** | 76 | 102 | 0.94 (190.08 MiB) |
| 10 | [Zenz v3.1 small (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.1-small-gguf) | 公式上流版 | **172/400 (43.0%)** | 72 | 100 | 2.44 (70.45 MiB) |
| 11 | [Zenz v3.1 small (FP32)](https://huggingface.co/Miwa-Keita/zenz-v3.1-small) | 公式上流版 | **171/400 (42.8%)** | 72 | 99 | 0.99 (172.53 MiB) |
| 12 | [Zenz v3.2 small (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.2-small-gguf) † | 公式上流版 | **152/400 (38.0%)** | 68 | 84 | 2.16 (70.45 MiB) |
| 13 | [Jinen v1 small (Q5_K_M)](https://huggingface.co/togatogah/jinen-v1-small.gguf) | 公式上流版 | **132/400 (33.0%)** | 61 | 71 | 1.56 (84.39 MiB) |
| 14 | [Zenz v3.2 xsmall (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.2-xsmall-gguf) | 公式上流版 | **123/400 (30.8%)** | 66 | 57 | 6.15 (20.00 MiB) |
| 15 | [Google 日本語入力 3.34.6260.0 (desktop TSF Top-1)](https://www.google.co.jp/ime/) | 公式製品 | **118/400 (29.5%)** | 55 | 63 | — |

**正答数/MiB** は、AFH-400 の正答数を公開された重みファイルのサイズ（1 MiB = 1,048,576 バイト）で割った値です。値が大きいほど、単位サイズあたりの正答数が多くなります。

<details>
<summary>全 32 システム（非公式・実験版を含む）を表示</summary>

| 順位 | モデル | 出所 | AFH-400 | 追加100問 | 従来300問 | 正答数/MiB |
|---:|---|---|---:|---:|---:|---:|
| 1 | [OpenAI 6.2 Astra (Low)](https://developers.openai.com/api/docs/models) | 公式サービス・ユーザー提供結果 | **390/400 (97.5%)** | 100 | 290 | — |
| 2 | [Gemini Neon (High)](https://ai.google.dev/gemini-api/docs/models) | 公式サービス・ユーザー提供結果 | **388/400 (97.0%)** | 100 | 288 | — |
| 3 | [Gemini 3.1 Pro (High)](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-1-pro/) | 公式サービス・ユーザー提供結果 | **384/400 (96.0%)** | 100 | 284 | — |
| 4 | [Gemini 3.7 Flash (High)](https://ai.google.dev/gemini-api/docs/models) | 公式サービス・ユーザー提供結果 | **382/400 (95.5%)** | 99 | 283 | — |
| 5 | [Nagamochi v1 Stage 2 (Q5_K_M)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage2-gguf) | 公式上流版 | **233/400 (58.2%)** | 79 | 154 | 3.08 (75.67 MiB) |
| 6 | [Nagamochi v1 Stage 2 (BF16)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage2) | 公式上流版 | **233/400 (58.2%)** | 81 | 152 | 1.23 (190.08 MiB) |
| 7 | Zenz v2.5 medium α0.5 merge (Q5_K_M) | ⚠️ **非公式** | **222/400 (55.5%)** | 79 | 143 | — |
| 8 | [Zenz v2.5 medium (official BF16)](https://huggingface.co/Miwa-Keita/zenz-v2.5-medium) | 公式上流版 | **216/400 (54.0%)** | 77 | 139 | 0.37 (590.36 MiB) |
| 9 | [Jinen v2 small official (Q5_K_M)](https://huggingface.co/togatogah/jinen-v2-small.gguf) † | 公式上流版 | **180/400 (45.0%)** | 68 | 112 | 2.33 (77.36 MiB) |
| 10 | [Nagamochi v1 Stage 1 (BF16)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage1) | 公式上流版 | **178/400 (44.5%)** | 76 | 102 | 0.94 (190.08 MiB) |
| 11 | Zenz v3.1 Aozora last2 cp100 α0.5 (Q5) | ⚠️ **非公式** | **177/400 (44.2%)** | 71 | 106 | — |
| 12 | [Zenz v3.1 small (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.1-small-gguf) | 公式上流版 | **172/400 (43.0%)** | 72 | 100 | 2.44 (70.45 MiB) |
| 13 | Zenz v3.1 Aozora last2 cp100 α0.75 (Q5) | ⚠️ **非公式** | **172/400 (43.0%)** | 72 | 100 | — |
| 14 | [Zenz v3.1 small (FP32)](https://huggingface.co/Miwa-Keita/zenz-v3.1-small) | 公式上流版 | **171/400 (42.8%)** | 72 | 99 | 0.99 (172.53 MiB) |
| 15 | Zenz v3.1 Aozora ctx64 full cp100 (Q5) | ⚠️ **非公式** | **169/400 (42.2%)** | 71 | 98 | — |
| 16 | Zenz 3.2+ anime/dictionary v2 α0.75 (Q5_K_M) | ⚠️ **非公式** | **158/400 (39.5%)** | 69 | 89 | — |
| 17 | Zenz v3.2 reconstructed ctx64 cp75 (Q5) | ⚠️ **非公式** | **154/400 (38.5%)** | 70 | 84 | — |
| 18 | Zenz v3.2 hard cp20 α0.75 (Q5) | ⚠️ **非公式** | **153/400 (38.2%)** | 69 | 84 | — |
| 19 | Zenz v3.2 hard cp20 (Q5) | ⚠️ **非公式** | **153/400 (38.2%)** | 70 | 83 | — |
| 20 | [Zenz v3.2 small (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.2-small-gguf) † | 公式上流版 | **152/400 (38.0%)** | 68 | 84 | 2.16 (70.45 MiB) |
| 21 | Zenz v3.2 hard cp20 α0.5 (Q5) | ⚠️ **非公式** | **150/400 (37.5%)** | 67 | 83 | — |
| 22 | Zenz v3.2 hard cp20 F32 merge (Q5) | ⚠️ **非公式** | **150/400 (37.5%)** | 68 | 82 | — |
| 23 | Zenz v3.2 hard cp20 α0.875 (Q5) | ⚠️ **非公式** | **149/400 (37.2%)** | 67 | 82 | — |
| 24 | Jinen v7 cp1750 (Q5_K_M) | ⚠️ **非公式** | **148/400 (37.0%)** | 66 | 82 | — |
| 25 | Jinen safe α0.75 (Q5_K_M) | ⚠️ **非公式** | **147/400 (36.8%)** | 64 | 83 | — |
| 26 | Jinen safe α0.50 (Q5_K_M) | ⚠️ **非公式** | **141/400 (35.2%)** | 61 | 80 | — |
| 27 | Jinen safe α0.25 (Q5_K_M) | ⚠️ **非公式** | **137/400 (34.2%)** | 61 | 76 | — |
| 28 | [Jinen v1 small (Q5_K_M)](https://huggingface.co/togatogah/jinen-v1-small.gguf) | 公式上流版 | **132/400 (33.0%)** | 61 | 71 | 1.56 (84.39 MiB) |
| 29 | [Zenz v3.2 xsmall (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.2-xsmall-gguf) | 公式上流版 | **123/400 (30.8%)** | 66 | 57 | 6.15 (20.00 MiB) |
| 30 | [Google 日本語入力 3.34.6260.0 (desktop TSF Top-1)](https://www.google.co.jp/ime/) | 公式製品 | **118/400 (29.5%)** | 55 | 63 | — |
| 31 | Shion v4.4 (FP32 greedy) † | ⚠️ **非公式** | **96/400 (24.0%)** | 60 | 36 | — |
| 32 | Shion v4.4 (INT8 greedy) | ⚠️ **非公式** | **94/400 (23.5%)** | 57 | 37 | — |

</details>
<!-- leaderboard:end -->

「公式」はテストしたモデルファイルまたはサービスの出所だけを表し、上流作者によるスコアの提出・検証・承認を意味しません。**⚠️ 非公式**はローカル実験成果物です。項目別の説明は [`results/models.json`](results/models.json) を参照してください。ホスト型モデルの名称・推論設定・出力はベンチマーク所有者が提供したものです。元の回答、ハッシュ、取り込み時の構文修正の記録を保存しています。† は追加 100 問の総合難易度調整で等しく参照した 3 モデルファミリーを示します。

## データセットの利用

- [`data/questions.jsonl`](data/questions.jsonl)：公開問題 400 問。
- [`data/answer_key.jsonl`](data/answer_key.jsonl)：正規解と許容表記。
- [`data/master.jsonl`](data/master.jsonl)：項目メタデータおよび根拠。
- [`prompts/one_shot_prompt.txt`](prompts/one_shot_prompt.txt)：LLM にそのまま渡せる一括評価プロンプト。
- [`results/leaderboard.json`](results/leaderboard.json) / [`results/leaderboard.csv`](results/leaderboard.csv)：機械可読リーダーボード。
- [`results/runs/`](results/runs)：32 システムの予測・得点・項目別結果。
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

追加 100 問は Zenz・Jinen・Shion の 3 ファミリーを等価に扱って総合難易度を調整したため、この 3 参照モデルに対する完全未見 holdout ではありません。他の 29 システム（Google 日本語入力を含む）は問題選択に使っていません。詳細は [`methodology/METHODOLOGY.md`](methodology/METHODOLOGY.md) を参照してください。

## 完全性

- 問題 SHA-256：`d1a16c3584ba5d5ddebd95f6f86070b59dcc51457983fe47445de92ef579ed48`
- 正解キー SHA-256：`ef313e41f3911b2f250b5c1051400739a6ca8c7e4d759169f63ad6cb8d6a1abc`
- リリース：`AFH-400 v3.3`

`python tools/validate_repository.py` で公開スナップショット全体を検証できます。
