# KanaKanji HardBench

[English](README.md) · **简体中文** · [日本語](README.ja.md)

KanaKanji HardBench 是面向日语假名汉字转换模型和桌面输入法的高难度、表记变体友好测试集及可复现榜单。当前版本为 **AFH-400 v3.3**，包含 1 道不计分示例和 400 道带短左文脉的正式题。

> **文脉范围：**全部正式题的 `suffix_text` 都为空。该榜单只比较**左文脉**转换能力，不评测 Zenz v3.2 的 `U+EE07` 右文脉功能。

这是独立的社区测试集，不是 [AJIMEE-Bench](https://github.com/azooKey/AJIMEE-Bench) 的官方版本，也未得到其维护者背书。

## 特点

- 400 道题覆盖语境同音词、固定搭配、专业术语、复合词边界、惯用语、动词表记、短语切分和述语搭配。
- Unicode NFC 规范化后，对全部预先接受的现代日语表记做 Top-1 精确匹配。
- 公开 32 个参测系统的完整预测和逐题计分明细。
- 明确披露模型来源：本地微调、合并、重建 checkpoint 和内部续训模型全部标为 **⚠️ 非官方/实验性**。
- Google 日本語入力采用真实 Windows 桌面 TSF 测试，不是 Mozc 替代结果。

## 榜单

<!-- leaderboard:start -->
### 官方模型（15）

| 排名 | 模型 | 来源 | AFH-400 | 新增100题 | 原300题 | 正确题数/MiB |
|---:|---|---|---:|---:|---:|---:|
| 1 | [OpenAI 6.2 Astra (Low)](https://developers.openai.com/api/docs/models) | 官方服务·用户提交结果 | **390/400 (97.5%)** | 100 | 290 | — |
| 2 | [Gemini Neon (High)](https://ai.google.dev/gemini-api/docs/models) | 官方服务·用户提交结果 | **388/400 (97.0%)** | 100 | 288 | — |
| 3 | [Gemini 3.1 Pro (High)](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-1-pro/) | 官方服务·用户提交结果 | **384/400 (96.0%)** | 100 | 284 | — |
| 4 | [Gemini 3.7 Flash (High)](https://ai.google.dev/gemini-api/docs/models) | 官方服务·用户提交结果 | **382/400 (95.5%)** | 99 | 283 | — |
| 5 | [Nagamochi v1 Stage 2 (Q5_K_M)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage2-gguf) | 上游官方 | **233/400 (58.2%)** | 79 | 154 | 3.08 (75.67 MiB) |
| 6 | [Nagamochi v1 Stage 2 (BF16)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage2) | 上游官方 | **233/400 (58.2%)** | 81 | 152 | 1.23 (190.08 MiB) |
| 7 | [Zenz v2.5 medium (official BF16)](https://huggingface.co/Miwa-Keita/zenz-v2.5-medium) | 上游官方 | **216/400 (54.0%)** | 77 | 139 | 0.37 (590.36 MiB) |
| 8 | [Jinen v2 small official (Q5_K_M)](https://huggingface.co/togatogah/jinen-v2-small.gguf) † | 上游官方 | **180/400 (45.0%)** | 68 | 112 | 2.33 (77.36 MiB) |
| 9 | [Nagamochi v1 Stage 1 (BF16)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage1) | 上游官方 | **178/400 (44.5%)** | 76 | 102 | 0.94 (190.08 MiB) |
| 10 | [Zenz v3.1 small (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.1-small-gguf) | 上游官方 | **172/400 (43.0%)** | 72 | 100 | 2.44 (70.45 MiB) |
| 11 | [Zenz v3.1 small (FP32)](https://huggingface.co/Miwa-Keita/zenz-v3.1-small) | 上游官方 | **171/400 (42.8%)** | 72 | 99 | 0.99 (172.53 MiB) |
| 12 | [Zenz v3.2 small (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.2-small-gguf) † | 上游官方 | **152/400 (38.0%)** | 68 | 84 | 2.16 (70.45 MiB) |
| 13 | [Jinen v1 small (Q5_K_M)](https://huggingface.co/togatogah/jinen-v1-small.gguf) | 上游官方 | **132/400 (33.0%)** | 61 | 71 | 1.56 (84.39 MiB) |
| 14 | [Zenz v3.2 xsmall (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.2-xsmall-gguf) | 上游官方 | **123/400 (30.8%)** | 66 | 57 | 6.15 (20.00 MiB) |
| 15 | [Google 日本語入力 3.34.6260.0 (desktop TSF Top-1)](https://www.google.co.jp/ime/) | 官方产品 | **118/400 (29.5%)** | 55 | 63 | — |

**正确题数/MiB** 为 AFH-400 答对题数除以发布的权重文件体积（1 MiB = 1,048,576 字节）。数值越高，单位体积答对的题越多。

<details>
<summary>展开全部 32 个系统（含非官方/实验性模型）</summary>

| 排名 | 模型 | 来源 | AFH-400 | 新增100题 | 原300题 | 正确题数/MiB |
|---:|---|---|---:|---:|---:|---:|
| 1 | [OpenAI 6.2 Astra (Low)](https://developers.openai.com/api/docs/models) | 官方服务·用户提交结果 | **390/400 (97.5%)** | 100 | 290 | — |
| 2 | [Gemini Neon (High)](https://ai.google.dev/gemini-api/docs/models) | 官方服务·用户提交结果 | **388/400 (97.0%)** | 100 | 288 | — |
| 3 | [Gemini 3.1 Pro (High)](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-1-pro/) | 官方服务·用户提交结果 | **384/400 (96.0%)** | 100 | 284 | — |
| 4 | [Gemini 3.7 Flash (High)](https://ai.google.dev/gemini-api/docs/models) | 官方服务·用户提交结果 | **382/400 (95.5%)** | 99 | 283 | — |
| 5 | [Nagamochi v1 Stage 2 (Q5_K_M)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage2-gguf) | 上游官方 | **233/400 (58.2%)** | 79 | 154 | 3.08 (75.67 MiB) |
| 6 | [Nagamochi v1 Stage 2 (BF16)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage2) | 上游官方 | **233/400 (58.2%)** | 81 | 152 | 1.23 (190.08 MiB) |
| 7 | Zenz v2.5 medium α0.5 merge (Q5_K_M) | ⚠️ **非官方** | **222/400 (55.5%)** | 79 | 143 | — |
| 8 | [Zenz v2.5 medium (official BF16)](https://huggingface.co/Miwa-Keita/zenz-v2.5-medium) | 上游官方 | **216/400 (54.0%)** | 77 | 139 | 0.37 (590.36 MiB) |
| 9 | [Jinen v2 small official (Q5_K_M)](https://huggingface.co/togatogah/jinen-v2-small.gguf) † | 上游官方 | **180/400 (45.0%)** | 68 | 112 | 2.33 (77.36 MiB) |
| 10 | [Nagamochi v1 Stage 1 (BF16)](https://huggingface.co/Miwa-Keita/nagamochi-v1-stage1) | 上游官方 | **178/400 (44.5%)** | 76 | 102 | 0.94 (190.08 MiB) |
| 11 | Zenz v3.1 Aozora last2 cp100 α0.5 (Q5) | ⚠️ **非官方** | **177/400 (44.2%)** | 71 | 106 | — |
| 12 | [Zenz v3.1 small (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.1-small-gguf) | 上游官方 | **172/400 (43.0%)** | 72 | 100 | 2.44 (70.45 MiB) |
| 13 | Zenz v3.1 Aozora last2 cp100 α0.75 (Q5) | ⚠️ **非官方** | **172/400 (43.0%)** | 72 | 100 | — |
| 14 | [Zenz v3.1 small (FP32)](https://huggingface.co/Miwa-Keita/zenz-v3.1-small) | 上游官方 | **171/400 (42.8%)** | 72 | 99 | 0.99 (172.53 MiB) |
| 15 | Zenz v3.1 Aozora ctx64 full cp100 (Q5) | ⚠️ **非官方** | **169/400 (42.2%)** | 71 | 98 | — |
| 16 | Zenz 3.2+ anime/dictionary v2 α0.75 (Q5_K_M) | ⚠️ **非官方** | **158/400 (39.5%)** | 69 | 89 | — |
| 17 | Zenz v3.2 reconstructed ctx64 cp75 (Q5) | ⚠️ **非官方** | **154/400 (38.5%)** | 70 | 84 | — |
| 18 | Zenz v3.2 hard cp20 α0.75 (Q5) | ⚠️ **非官方** | **153/400 (38.2%)** | 69 | 84 | — |
| 19 | Zenz v3.2 hard cp20 (Q5) | ⚠️ **非官方** | **153/400 (38.2%)** | 70 | 83 | — |
| 20 | [Zenz v3.2 small (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.2-small-gguf) † | 上游官方 | **152/400 (38.0%)** | 68 | 84 | 2.16 (70.45 MiB) |
| 21 | Zenz v3.2 hard cp20 α0.5 (Q5) | ⚠️ **非官方** | **150/400 (37.5%)** | 67 | 83 | — |
| 22 | Zenz v3.2 hard cp20 F32 merge (Q5) | ⚠️ **非官方** | **150/400 (37.5%)** | 68 | 82 | — |
| 23 | Zenz v3.2 hard cp20 α0.875 (Q5) | ⚠️ **非官方** | **149/400 (37.2%)** | 67 | 82 | — |
| 24 | Jinen v7 cp1750 (Q5_K_M) | ⚠️ **非官方** | **148/400 (37.0%)** | 66 | 82 | — |
| 25 | Jinen safe α0.75 (Q5_K_M) | ⚠️ **非官方** | **147/400 (36.8%)** | 64 | 83 | — |
| 26 | Jinen safe α0.50 (Q5_K_M) | ⚠️ **非官方** | **141/400 (35.2%)** | 61 | 80 | — |
| 27 | Jinen safe α0.25 (Q5_K_M) | ⚠️ **非官方** | **137/400 (34.2%)** | 61 | 76 | — |
| 28 | [Jinen v1 small (Q5_K_M)](https://huggingface.co/togatogah/jinen-v1-small.gguf) | 上游官方 | **132/400 (33.0%)** | 61 | 71 | 1.56 (84.39 MiB) |
| 29 | [Zenz v3.2 xsmall (Q5_K_M)](https://huggingface.co/Miwa-Keita/zenz-v3.2-xsmall-gguf) | 上游官方 | **123/400 (30.8%)** | 66 | 57 | 6.15 (20.00 MiB) |
| 30 | [Google 日本語入力 3.34.6260.0 (desktop TSF Top-1)](https://www.google.co.jp/ime/) | 官方产品 | **118/400 (29.5%)** | 55 | 63 | — |
| 31 | Shion v4.4 (FP32 greedy) † | ⚠️ **非官方** | **96/400 (24.0%)** | 60 | 36 | — |
| 32 | Shion v4.4 (INT8 greedy) | ⚠️ **非官方** | **94/400 (23.5%)** | 57 | 37 | — |

</details>
<!-- leaderboard:end -->

“官方”只描述受测模型文件或服务的来源，并不代表上游作者提交、核验或认可这些分数。**⚠️ 非官方**项目均为本地实验产物；逐项说明见 [`results/models.json`](results/models.json)。托管模型的名称、推理设置和输出由测试集维护者提供。仓库保存原始答卷、哈希和导入时的语法修复记录。† 表示新增 100 题在总体难度校准时等权参考的三个模型家族。

## 使用测试集

- [`data/questions.jsonl`](data/questions.jsonl)：400 道公开题面。
- [`data/answer_key.jsonl`](data/answer_key.jsonl)：标准答案及所有接受表记。
- [`data/master.jsonl`](data/master.jsonl)：完整题目元数据与理由。
- [`prompts/one_shot_prompt.txt`](prompts/one_shot_prompt.txt)：可直接发送给 LLM 的一键提示词。
- [`results/leaderboard.json`](results/leaderboard.json) / [`results/leaderboard.csv`](results/leaderboard.csv)：机器可读榜单。
- [`results/runs/`](results/runs)：32 个系统的预测、总分和逐题明细。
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

新增 100 题以 Zenz、Jinen、Shion 三个家族等权校准总体难度，因此对这三个参考模型并非完全未见的封闭测试；其余 29 个系统（包括 Google 日本語入力）没有参与选题。完整披露见 [`methodology/METHODOLOGY.md`](methodology/METHODOLOGY.md)。

## 完整性

- 题面 SHA-256：`d1a16c3584ba5d5ddebd95f6f86070b59dcc51457983fe47445de92ef579ed48`
- 金标 SHA-256：`ef313e41f3911b2f250b5c1051400739a6ca8c7e4d759169f63ad6cb8d6a1abc`
- 版本：`AFH-400 v3.3`

运行 `python tools/validate_repository.py` 可验证整个公开快照。
