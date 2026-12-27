# KanaKanji HardBench

[English](README.md) · **简体中文** · [日本語](README.ja.md)

KanaKanji HardBench 是面向日语假名汉字转换模型和桌面输入法的高难度、表记变体友好测试集及可复现榜单。当前版本为 **AFH-400 v3.3**，包含 1 道不计分示例和 400 道带短左文脉的正式题。

> **文脉范围：**全部正式题的 `suffix_text` 都为空。该榜单只比较**左文脉**转换能力，不评测 Zenz v3.2 的 `U+EE07` 右文脉功能。

这是独立的社区测试集，不是 [AJIMEE-Bench](https://github.com/azooKey/AJIMEE-Bench) 的官方版本，也未得到其维护者背书。

## 特点

- 400 道题覆盖语境同音词、固定搭配、专业术语、复合词边界、惯用语、动词表记、短语切分和述语搭配。
- Unicode NFC 规范化后，对全部预先接受的现代日语表记做 Top-1 精确匹配。
- 公开 47 个参测系统的完整预测和逐题计分明细。
- 明确披露模型来源：本地微调、合并、重建 checkpoint 和内部续训模型全部标为 **⚠️ 非官方/实验性**。
- Google 日本語入力采用真实 Windows 桌面 TSF 测试，不是 Mozc 替代结果。

## 榜单

<!-- leaderboard:start -->
### 官方模型（30）

| 排名 | 模型 | 来源 | AFH-400 | 新增100题 | 原300题 | 正确题数/MiB |
|---:|---|---|---:|---:|---:|---:|
| 1 | [OpenAI 6.2 Astra (Low)](https://developers.openai.com/api/docs/models) | 官方服务·用户提交结果 | **390/400 (97.50%)** ‡ | 100 | 290 | — |
| 2 | [Genmai 90M v2.1.2 (Core ML INT8)](https://huggingface.co/subdiox/genmai-90M/tree/v2.1.2-coreml) | 上游官方 | **333/400 (83.25%)** | 93 | 240 | 3.42 (97.41 MiB) |
| 3 | [Mitsume v1 medium (FP16)](https://huggingface.co/sizumita/mitsume-v1-medium) | 上游官方 | **280/400 (70.00%)** | 85 | 195 | 0.66 (422.46 MiB) |
| 4 | [Mitsume v1 medium (MLX INT4)](https://huggingface.co/sizumita/mitsume-v1-medium-mlx) | 上游官方 | **265/400 (66.25%)** | 83 | 182 | 1.40 (189.60 MiB) |
| 5 | [Nagamochi v1 Stage 2 (Q5_K_M) + azooKey](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage2-gguf) | 上游官方 | **235/400 (58.75%)** | 79 | 156 | 3.11 (75.67 MiB) |
| 6 | [Nagamochi v1 Stage 2 (Q5_K_M)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage2-gguf) | 上游官方 | **233/400 (58.25%)** | 79 | 154 | 3.08 (75.67 MiB) |
| 7 | [Nagamochi v1 Stage 2 (BF16)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage2) | 上游官方 | **233/400 (58.25%)** | 81 | 152 | 1.23 (190.08 MiB) |
| 8 | [Mitsume v1 small (MLX INT8)](https://huggingface.co/sizumita/mitsume-v1-small-mlx) | 上游官方 | **220/400 (55.00%)** | 75 | 145 | 3.97 (55.43 MiB) |
| 9 | [Mitsume v1 small (FP16)](https://huggingface.co/sizumita/mitsume-v1-small) | 上游官方 | **218/400 (54.50%)** | 76 | 142 | 2.61 (83.54 MiB) |
| 10 | [Zenz v2.5 medium (official BF16)](https://huggingface.co/Miwa-Keita/zenz-v2.5-medium) | 上游官方 | **216/400 (54.00%)** | 77 | 139 | 0.37 (590.36 MiB) |
| 11 | [Mitsume v1 xsmall (FP16)](https://huggingface.co/sizumita/mitsume-v1-xsmall) | 上游官方 | **201/400 (50.25%)** | 76 | 125 | 3.95 (50.87 MiB) |
| 12 | [Mitsume v1 xsmall (MLX INT8)](https://huggingface.co/sizumita/mitsume-v1-xsmall-mlx) | 上游官方 | **200/400 (50.00%)** | 74 | 126 | 5.88 (34.00 MiB) |
| 13 | [Jinen v2 small official (Q5_K_M)](https://huggingface.co/togatogah/jinen-v2-small.gguf) † | 上游官方 | **180/400 (45.00%)** | 68 | 112 | 2.33 (77.36 MiB) |
| 14 | [Nagamochi v1 Stage 1 (Q5_K_M) + azooKey](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage1-gguf) | 上游官方 | **180/400 (45.00%)** | 76 | 104 | 2.38 (75.67 MiB) |
| 15 | [Nagamochi v1 Stage 1 (BF16)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage1) | 上游官方 | **178/400 (44.50%)** | 76 | 102 | 0.94 (190.08 MiB) |
| 16 | [Nagamochi v1 Stage 1 (Q5_K_M)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage1-gguf) | 上游官方 | **176/400 (44.00%)** | 76 | 100 | 2.33 (75.67 MiB) |
| 17 | [Zenz v3.1 small (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.1-small-gguf) | 上游官方 | **172/400 (43.00%)** | 72 | 100 | 2.44 (70.45 MiB) |
| 18 | [Zenz v3.1 small (FP32)](https://huggingface.co/Miwa-Keita/zenz-v3.1-small) | 上游官方 | **171/400 (42.75%)** | 72 | 99 | 0.99 (172.53 MiB) |
| 19 | [Sweet-Zenz v1.2 small (Q8_0)](https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-small-gguf) | 上游官方 | **168/400 (42.00%)** | 72 | 96 | 1.78 (94.39 MiB) |
| 20 | [Mitsume v1 nano (FP16)](https://huggingface.co/sizumita/mitsume-v1-nano) | 上游官方 | **164/400 (41.00%)** | 71 | 93 | 8.70 (18.85 MiB) |
| 21 | [Mitsume v1 nano (MLX INT8)](https://huggingface.co/sizumita/mitsume-v1-nano-mlx) | 上游官方 | **160/400 (40.00%)** | 70 | 90 | 12.81 (12.49 MiB) |
| 22 | [Daifuku prototype v1 ctx256 (IQ4_XS)](https://huggingface.co/haruuuuu-1256/daifuku-prototype-v1) | 上游官方 | **156/400 (39.00%)** | 65 | 91 | 3.52 (44.30 MiB) |
| 23 | [Zenz v3.2 small (BF16)](https://huggingface.co/Miwa-Keita/zenz-v3.2-small) | 上游官方 | **153/400 (38.25%)** | 69 | 84 | 0.89 (172.53 MiB) |
| 24 | [Zenz v3.2 small (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.2-small-gguf) † | 上游官方 | **152/400 (38.00%)** | 68 | 84 | 2.16 (70.45 MiB) |
| 25 | [Jinen v1 small (Q5_K_M)](https://huggingface.co/togatogah/jinen-v1-small.gguf) | 上游官方 | **132/400 (33.00%)** | 61 | 71 | 1.56 (84.39 MiB) |
| 26 | [Zenz v3.5 xsmall (Q8_0)](https://huggingface.co/Miwa-Keita/zenz-v3.5-xsmall-gguf) | 上游官方 | **125/400 (31.25%)** | 63 | 62 | 2.24 (55.71 MiB) |
| 27 | [Zenz v3.2 xsmall (BF16)](https://huggingface.co/Miwa-Keita/zenz-v3.2-xsmall) | 上游官方 | **125/400 (31.25%)** | 67 | 58 | 2.91 (42.94 MiB) |
| 28 | [Zenz v3.2 xsmall (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.2-xsmall-gguf) | 上游官方 | **123/400 (30.75%)** | 66 | 57 | 6.15 (20.00 MiB) |
| 29 | [Google 日本語入力 3.34.6260.0 (desktop TSF Top-1)](https://www.google.co.jp/ime/) | 官方产品 | **118/400 (29.50%)** | 55 | 63 | — |
| 30 | [Sweet-Zenz v1.2 xsmall (Q8_0)](https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-xsmall-gguf) | 上游官方 | **112/400 (28.00%)** | 63 | 49 | 4.56 (24.58 MiB) |

‡ Astra 在新增 100 题中拿到满分。复核其余 10 道失分题时，发现 3 题给出了合理的同音答案，2 题既有题面歧义又多写了解释，3 题选中了金标词但把解释一并写入答案，另有 2 题确实转错了词。[逐题复核](methodology/METHODOLOGY.md#hosted-model-reference)

**正确题数/MiB** 为 AFH-400 答对题数除以发布的权重文件体积（1 MiB = 1,048,576 字节），越高越好。计算时不计入 [Nagamochi + azooKey](methodology/METHODOLOGY.md#nagamochi-with-azookey) 的默认词典（30.78 MiB）、[Genmai](methodology/METHODOLOGY.md#genmai-90m-v212-core-ml-int8) 的词典（38.41 MiB）和 [Mitsume](methodology/METHODOLOGY.md#mitsume-v1-protocol) 随附的词典（155.70–155.71 MiB）。Mitsume 标注的是权重发布格式。

<details>
<summary>展开全部 47 个系统（含非官方/实验性模型）</summary>

| 排名 | 模型 | 来源 | AFH-400 | 新增100题 | 原300题 | 正确题数/MiB |
|---:|---|---|---:|---:|---:|---:|
| 1 | [OpenAI 6.2 Astra (Low)](https://developers.openai.com/api/docs/models) | 官方服务·用户提交结果 | **390/400 (97.50%)** ‡ | 100 | 290 | — |
| 2 | [Genmai 90M v2.1.2 (Core ML INT8)](https://huggingface.co/subdiox/genmai-90M/tree/v2.1.2-coreml) | 上游官方 | **333/400 (83.25%)** | 93 | 240 | 3.42 (97.41 MiB) |
| 3 | [Mitsume v1 medium (FP16)](https://huggingface.co/sizumita/mitsume-v1-medium) | 上游官方 | **280/400 (70.00%)** | 85 | 195 | 0.66 (422.46 MiB) |
| 4 | [Mitsume v1 medium (MLX INT4)](https://huggingface.co/sizumita/mitsume-v1-medium-mlx) | 上游官方 | **265/400 (66.25%)** | 83 | 182 | 1.40 (189.60 MiB) |
| 5 | [Nagamochi v1 Stage 2 (Q5_K_M) + azooKey](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage2-gguf) | 上游官方 | **235/400 (58.75%)** | 79 | 156 | 3.11 (75.67 MiB) |
| 6 | [Nagamochi v1 Stage 2 (Q5_K_M)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage2-gguf) | 上游官方 | **233/400 (58.25%)** | 79 | 154 | 3.08 (75.67 MiB) |
| 7 | [Nagamochi v1 Stage 2 (BF16)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage2) | 上游官方 | **233/400 (58.25%)** | 81 | 152 | 1.23 (190.08 MiB) |
| 8 | Zenz v2.5 medium α0.5 merge (Q5_K_M) | ⚠️ **非官方** | **222/400 (55.50%)** | 79 | 143 | — |
| 9 | [Mitsume v1 small (MLX INT8)](https://huggingface.co/sizumita/mitsume-v1-small-mlx) | 上游官方 | **220/400 (55.00%)** | 75 | 145 | 3.97 (55.43 MiB) |
| 10 | [Mitsume v1 small (FP16)](https://huggingface.co/sizumita/mitsume-v1-small) | 上游官方 | **218/400 (54.50%)** | 76 | 142 | 2.61 (83.54 MiB) |
| 11 | [Zenz v2.5 medium (official BF16)](https://huggingface.co/Miwa-Keita/zenz-v2.5-medium) | 上游官方 | **216/400 (54.00%)** | 77 | 139 | 0.37 (590.36 MiB) |
| 12 | [Mitsume v1 xsmall (FP16)](https://huggingface.co/sizumita/mitsume-v1-xsmall) | 上游官方 | **201/400 (50.25%)** | 76 | 125 | 3.95 (50.87 MiB) |
| 13 | [Mitsume v1 xsmall (MLX INT8)](https://huggingface.co/sizumita/mitsume-v1-xsmall-mlx) | 上游官方 | **200/400 (50.00%)** | 74 | 126 | 5.88 (34.00 MiB) |
| 14 | [Jinen v2 small official (Q5_K_M)](https://huggingface.co/togatogah/jinen-v2-small.gguf) † | 上游官方 | **180/400 (45.00%)** | 68 | 112 | 2.33 (77.36 MiB) |
| 15 | [Nagamochi v1 Stage 1 (Q5_K_M) + azooKey](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage1-gguf) | 上游官方 | **180/400 (45.00%)** | 76 | 104 | 2.38 (75.67 MiB) |
| 16 | [Nagamochi v1 Stage 1 (BF16)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage1) | 上游官方 | **178/400 (44.50%)** | 76 | 102 | 0.94 (190.08 MiB) |
| 17 | Zenz v3.1 Aozora last2 cp100 α0.5 (Q5) | ⚠️ **非官方** | **177/400 (44.25%)** | 71 | 106 | — |
| 18 | [Nagamochi v1 Stage 1 (Q5_K_M)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage1-gguf) | 上游官方 | **176/400 (44.00%)** | 76 | 100 | 2.33 (75.67 MiB) |
| 19 | [Zenz v3.1 small (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.1-small-gguf) | 上游官方 | **172/400 (43.00%)** | 72 | 100 | 2.44 (70.45 MiB) |
| 20 | Zenz v3.1 Aozora last2 cp100 α0.75 (Q5) | ⚠️ **非官方** | **172/400 (43.00%)** | 72 | 100 | — |
| 21 | [Zenz v3.1 small (FP32)](https://huggingface.co/Miwa-Keita/zenz-v3.1-small) | 上游官方 | **171/400 (42.75%)** | 72 | 99 | 0.99 (172.53 MiB) |
| 22 | Zenz v3.1 Aozora ctx64 full cp100 (Q5) | ⚠️ **非官方** | **169/400 (42.25%)** | 71 | 98 | — |
| 23 | [Sweet-Zenz v1.2 small (Q8_0)](https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-small-gguf) | 上游官方 | **168/400 (42.00%)** | 72 | 96 | 1.78 (94.39 MiB) |
| 24 | [Mitsume v1 nano (FP16)](https://huggingface.co/sizumita/mitsume-v1-nano) | 上游官方 | **164/400 (41.00%)** | 71 | 93 | 8.70 (18.85 MiB) |
| 25 | [Mitsume v1 nano (MLX INT8)](https://huggingface.co/sizumita/mitsume-v1-nano-mlx) | 上游官方 | **160/400 (40.00%)** | 70 | 90 | 12.81 (12.49 MiB) |
| 26 | Zenz 3.2+ anime/dictionary v2 α0.75 (Q5_K_M) | ⚠️ **非官方** | **158/400 (39.50%)** | 69 | 89 | — |
| 27 | [Daifuku prototype v1 ctx256 (IQ4_XS)](https://huggingface.co/haruuuuu-1256/daifuku-prototype-v1) | 上游官方 | **156/400 (39.00%)** | 65 | 91 | 3.52 (44.30 MiB) |
| 28 | Zenz v3.2 reconstructed ctx64 cp75 (Q5) | ⚠️ **非官方** | **154/400 (38.50%)** | 70 | 84 | — |
| 29 | Zenz v3.2 hard cp20 α0.75 (Q5) | ⚠️ **非官方** | **153/400 (38.25%)** | 69 | 84 | — |
| 30 | Zenz v3.2 hard cp20 (Q5) | ⚠️ **非官方** | **153/400 (38.25%)** | 70 | 83 | — |
| 31 | [Zenz v3.2 small (BF16)](https://huggingface.co/Miwa-Keita/zenz-v3.2-small) | 上游官方 | **153/400 (38.25%)** | 69 | 84 | 0.89 (172.53 MiB) |
| 32 | [Zenz v3.2 small (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.2-small-gguf) † | 上游官方 | **152/400 (38.00%)** | 68 | 84 | 2.16 (70.45 MiB) |
| 33 | Zenz v3.2 hard cp20 α0.5 (Q5) | ⚠️ **非官方** | **150/400 (37.50%)** | 67 | 83 | — |
| 34 | Zenz v3.2 hard cp20 F32 merge (Q5) | ⚠️ **非官方** | **150/400 (37.50%)** | 68 | 82 | — |
| 35 | Zenz v3.2 hard cp20 α0.875 (Q5) | ⚠️ **非官方** | **149/400 (37.25%)** | 67 | 82 | — |
| 36 | Jinen v7 cp1750 (Q5_K_M) | ⚠️ **非官方** | **148/400 (37.00%)** | 66 | 82 | — |
| 37 | Jinen safe α0.75 (Q5_K_M) | ⚠️ **非官方** | **147/400 (36.75%)** | 64 | 83 | — |
| 38 | Jinen safe α0.50 (Q5_K_M) | ⚠️ **非官方** | **141/400 (35.25%)** | 61 | 80 | — |
| 39 | Jinen safe α0.25 (Q5_K_M) | ⚠️ **非官方** | **137/400 (34.25%)** | 61 | 76 | — |
| 40 | [Jinen v1 small (Q5_K_M)](https://huggingface.co/togatogah/jinen-v1-small.gguf) | 上游官方 | **132/400 (33.00%)** | 61 | 71 | 1.56 (84.39 MiB) |
| 41 | [Zenz v3.5 xsmall (Q8_0)](https://huggingface.co/Miwa-Keita/zenz-v3.5-xsmall-gguf) | 上游官方 | **125/400 (31.25%)** | 63 | 62 | 2.24 (55.71 MiB) |
| 42 | [Zenz v3.2 xsmall (BF16)](https://huggingface.co/Miwa-Keita/zenz-v3.2-xsmall) | 上游官方 | **125/400 (31.25%)** | 67 | 58 | 2.91 (42.94 MiB) |
| 43 | [Zenz v3.2 xsmall (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.2-xsmall-gguf) | 上游官方 | **123/400 (30.75%)** | 66 | 57 | 6.15 (20.00 MiB) |
| 44 | [Google 日本語入力 3.34.6260.0 (desktop TSF Top-1)](https://www.google.co.jp/ime/) | 官方产品 | **118/400 (29.50%)** | 55 | 63 | — |
| 45 | [Sweet-Zenz v1.2 xsmall (Q8_0)](https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-xsmall-gguf) | 上游官方 | **112/400 (28.00%)** | 63 | 49 | 4.56 (24.58 MiB) |
| 46 | Shion v4.4 (FP32 greedy) † | ⚠️ **非官方** | **96/400 (24.00%)** | 60 | 36 | — |
| 47 | Shion v4.4 (INT8 greedy) | ⚠️ **非官方** | **94/400 (23.50%)** | 57 | 37 | — |

</details>
<!-- leaderboard:end -->

![首选正确率与模型权重大小](results/AFH-400-en.png)

“官方”只描述受测模型文件或服务的来源，并不代表上游作者提交、核验或认可这些分数。**⚠️ 非官方**项目均为本地实验产物；逐项说明见 [`results/models.json`](results/models.json)。托管模型的名称、推理设置和输出由测试集维护者提供。仓库保存原始答卷、哈希和导入时的语法修复记录。† 表示新增 100 题在总体难度校准时等权参考的三个模型家族。

## 使用测试集

- [`data/questions.jsonl`](data/questions.jsonl)：400 道公开题面。
- [`data/answer_key.jsonl`](data/answer_key.jsonl)：标准答案及所有接受表记。
- [`data/master.jsonl`](data/master.jsonl)：完整题目元数据与理由。
- [`prompts/one_shot_prompt.txt`](prompts/one_shot_prompt.txt)：可直接发送给 LLM 的一键提示词。
- [`results/leaderboard.json`](results/leaderboard.json) / [`results/leaderboard.csv`](results/leaderboard.csv)：机器可读榜单。
- [`results/runs/`](results/runs)：47 个系统的预测、总分和逐题明细。
- [`methodology/release_manifest.json`](methodology/release_manifest.json)：发布哈希及公开文件映射。
- [`methodology/google_run_manifest.json`](methodology/google_run_manifest.json)：去除本机路径后的桌面 Google 输入法测试协议。
- [`results/runs/wanxiang_zenz32_depth15_hardmine_v2_alpha075_q5/run_manifest.json`](results/runs/wanxiang_zenz32_depth15_hardmine_v2_alpha075_q5/run_manifest.json)：去除本机路径后的万象在用 Zenz 模型身份与推理协议。

预测文件须按顺序包含 400 行 JSONL：

```json
{"id":"AFH-001","prediction":"公演"}
```

使用 Python 3.10+ 计分，无第三方依赖：

```bash
python tools/evaluate.py path/to/predictions.jsonl
```

## 计分与审计

主指标为 NFC 规范化后，对任一接受答案的 Top-1 精确匹配；同分时按 micro-CER 排序。最终匿名审计统一补入合法表记，修复 19 道欠限定题目，并替换 5 个残余边界案例。每一道改题都让全部参测系统重新推理，再统一重算。v3.3 仅修补答案键：根据两份新提交补入 4 个有辞书依据的表记变体，并用保存的预测对全部 26 个系统统一重算；题面没有变化。

新增 100 题以 Zenz、Jinen、Shion 三个家族等权校准总体难度，因此对这三个参考模型并非完全未见的封闭测试；其余 44 个系统（包括 Google 日本語入力）没有参与选题。完整披露见 [`methodology/METHODOLOGY.md`](methodology/METHODOLOGY.md)。

## 完整性

- 题面 SHA-256：`d1a16c3584ba5d5ddebd95f6f86070b59dcc51457983fe47445de92ef579ed48`
- 金标 SHA-256：`ef313e41f3911b2f250b5c1051400739a6ca8c7e4d759169f63ad6cb8d6a1abc`
- 版本：`AFH-400 v3.3`

运行 `python tools/validate_repository.py` 可验证整个公开快照。
