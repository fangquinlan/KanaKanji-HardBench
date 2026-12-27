# Methodology

## Scope

AFH-400 v3.3 evaluates Japanese kana-kanji conversion as an exact Top-1 task. Each item supplies a short left context and a katakana reading. A system must return only the surface string corresponding to the reading; the context itself is not part of the answer.

All 400 published `suffix_text` values are empty. AFH-400 therefore measures left-context conversion only. In particular, its Zenz v3.2 rows do **not** measure the model's `U+EE07` right-context feature and must not be presented as a full bidirectional-context evaluation.

The release contains one unscored example and 400 scored items. Items AFH-001–300 were frozen from AFH-300 v2.2. AFH-301–400 form a separately authored round with 25 contextual homophones, 25 idiomatic phrases, 15 orthographic verbs, 20 phrase-segmentation items, and 15 predicate-collocation items. Their left contexts contain 2–9 Unicode code points.

## Scoring

Predictions and accepted outputs are normalized to Unicode NFC. An item is correct if the entire prediction exactly equals any string in its predeclared `accepted_outputs` list. The primary score is the number correct out of 400. Micro character error rate is used only to order equal exact scores.

## Zenz v3.2 reproducibility retest (2026-08-24)

Zenz v3.2 small Q5_K_M was rerun with the prompt order recommended for Zenz v3: `U+EE02 + left_context[-40:] + U+EE00 + katakana_input + U+EE01`. Deterministic greedy decoding used the official azooKey llama.cpp fork at tag `b4846` on its AVX2 CPU backend. The rerun scored **152/400 (38.0%)**, split as 84/300 on the original set and 68/100 on the added round. It reproduced 380 of the previously published 400 prediction strings; eight previously wrong items became correct and three previously correct items became wrong, for a net gain of five.

The controlled Zenz v3.1 small Q5_K_M rerun scored **172/400 (43.0%)** under the same runtime and prompt, split as 100/300 and 72/100. Its leaderboard row was refreshed as well. Thus backend drift explains part, but not most, of the v3.1/v3.2 gap on this left-only benchmark. Artifact hashes and the full protocol are recorded in the [v3.1](../results/runs/zenz_v3_1_small_q5/run_manifest.json) and [v3.2](../results/runs/zenz_v3_2_small_q5/run_manifest.json) run manifests.

The converter repository's standalone `zenz_evaluate` helper is not used here: at the inspected revision it constructs the legacy input-before-context prompt and does not incorporate `right_context`. The benchmark runner keeps prompt construction explicit in [`tools/run_zenz_server.py`](../tools/run_zenz_server.py).

## Zenz v3.2 Safetensors retest (2026-12-12)

The December 11 [small](../results/runs/zenz_v3_2_small_bf16/run_manifest.json) and [xsmall](../results/runs/zenz_v3_2_xsmall_bf16/run_manifest.json) releases contain BF16 weights. The [Transformers runner](../tools/run_zenz_hf.py) loaded them in FP32 on CPU, used the same `v3-left` prompts without BOS, and decoded greedily. Both snapshots map `</s>` to ID 3 in the vocabulary, while `generation_config.json` specifies ID 2 (`<s>`). The runner stops at the tokenizer's `</s>` and preserves all preceding text, including any `U+EE08` alignment separators. Only xsmall on AFH-192 reached the 64-token limit; its full output was scored.

| Release | BF16 | Published Q5_K_M | Identical predictions | Newly correct | Newly wrong |
|---|---:|---:|---:|---:|---:|
| small | 153/400 | 152/400 | 370 | 6 | 5 |
| xsmall | 125/400 | 123/400 | 341 | 12 | 10 |

The comparison uses the archived Q5_K_M predictions. Both the runtime and the weight format differ, so the score differences cannot be attributed to quantization alone.

## Zenz v3.5 xsmall Q8_0 (2026-12-12)

The [official GGUF](https://huggingface.co/Miwa-Keita/zenz-v3.5-xsmall-gguf) uses the `zenz-hc4` architecture. We built the [azooKey llama.cpp fork](https://github.com/azooKey/llama.cpp/pull/1) for AVX2 CPU and reused the [GGUF runner](../tools/run_nagamochi.py) with `v3-left` prompts, no BOS, greedy decoding and a 64-token limit. All 400 outputs reached EOS. Replaying the questions in reverse order reproduced every prediction.

The model scored **125/400** (62/300 original, 63/100 added). Against v3.2 xsmall Q5_K_M, it gained 33 items and lost 31. Against v3.2 xsmall BF16, it gained 30 and lost 30. The [run manifest](../results/runs/zenz_v3_5_xsmall_q8/run_manifest.json) lists the changed items. These comparisons use the published files, not matched quantization levels.

## Nagamochi v1 protocol

Nagamochi Stage 1 and Stage 2 BF16 ran with PyTorch and the upstream RWKV-7 implementation. Stage 2 Q5_K_M ran with llama.cpp and the GGUF's embedded tokenizer. All three runs used the `v3-left` prompt above, with no BOS token and a fresh model state for each item. The two tokenizers produced identical prompt token IDs for all 400 items. Greedy decoding used a 32-token cap, and all outputs reached EOS. The [Stage 1 BF16](../results/runs/nagamochi_v1_stage1_bf16/run_manifest.json), [Stage 2 BF16](../results/runs/nagamochi_v1_stage2_bf16/run_manifest.json), and [Stage 2 Q5_K_M](../results/runs/nagamochi_v1_stage2_q5/run_manifest.json) manifests record the exact revisions, hashes, and replay commands.

### Nagamochi with azooKey

The `+ azooKey` rows use the upstream [experimental Nagamochi backend](https://github.com/azooKey/AzooKeyKanaKanjiConverter/pull/388) and azooKey's [default conversion dictionary](https://github.com/ensan-hcl/azooKey_dictionary_storage/tree/b96b78357d5697eea1809850aad0a8032995aa65/Dictionary). The dictionary belongs to the converter, not the GGUF. Its 32,279,265 bytes (30.78 MiB) are separate from the 75.67 MiB of model weights used for Correct/MiB.

On December 12, 2026, we compared both official Q5_K_M releases with standalone greedy decoding. The new [Stage 1 standalone run](../results/runs/nagamochi_v1_stage1_q5/run_manifest.json) followed the Stage 2 llama.cpp protocol above. Each pair uses identical GGUF bytes. The comparisons measure the complete change in runtime, candidate search and ranking, not the dictionary in isolation.

| Q5_K_M | Standalone | With azooKey | Identical predictions | Newly correct | Newly wrong |
|---|---:|---:|---:|---:|---:|
| [Stage 1](../results/runs/nagamochi_v1_stage1_q5_azkkc/run_manifest.json) | 176/400 | 180/400 | 390 | 5 | 1 |
| [Stage 2](../results/runs/nagamochi_v1_stage2_q5_azkkc/run_manifest.json) | 233/400 | 235/400 | 385 | 4 | 2 |

For example, Stage 2 changed `消耗` to `小康` after `病状は` (AFH-004). Both stages changed `登る` to `登` after `階段を` (AFH-312), losing the verb ending. The [dictionary-only control](azkkc_dictionary_predictions.jsonl) with the neural backend off scored 87/400 (45/300 and 42/100).

The [Swift runner](../tools/run_nagamochi_azkkc.swift) uses `withDefaultDictionary()` and the `ZenzaiCPU` trait on Apple Silicon. It passes direct hiragana input and up to 40 characters of left context, disables predictions, learning and correction history, and clears composition and memoization between items. It checks model loading and takes the first main candidate whose full reading matches the input, following the upstream [evaluation filter](https://github.com/azooKey/AzooKeyKanaKanjiConverter/blob/313ddcd6f820f0fb910f771d6d9b204325350a1a/Sources/CliTool/Subcommands/EvaluateCommand.swift#L53-L55). All three runs returned 400 nonempty predictions.

To reproduce the two combined runs and the control on an Apple Silicon Mac with Xcode and CMake, run `bash tools/run_nagamochi_azkkc.sh output` from the benchmark root. Score any of `output/stage1.jsonl`, `output/stage2.jsonl` or `output/dictionary.jsonl` with `python tools/evaluate.py FILE`.

## Sweet-Zenz and Daifuku (2026-12-13)

We tested the author-recommended [Sweet-Zenz v1.2 small](../results/runs/sweet_zenz_v1_2_small_q8/run_manifest.json) and [xsmall](../results/runs/sweet_zenz_v1_2_xsmall_q8/run_manifest.json) Q8_0 files and the [Daifuku prototype v1 ctx256 IQ4_XS](../results/runs/daifuku_prototype_v1_ctx256_iq4_xs/run_manifest.json) release. These are haruuuuu-1256 releases, listed separately from Miwa-Keita’s Zenz series.

All three used llama.cpp b13098 on CPU, `v3-left` prompts, no BOS, greedy decoding and a 64-token limit. For Sweet-Zenz, `--override-kv tokenizer.ggml.pre=str:gpt-2` selects the GPT-2 splitting rule used by [azooKey for `gpt2-small-japanese-char`](https://github.com/azooKey/llama.cpp/blob/1d50055985c521dde0d784f042b8fbc5fcd6958e/src/llama-vocab.cpp#L341-L348). Daifuku used its embedded default. All 1,200 outputs reached EOS and matched the reverse-order replay exactly.

## Mitsume v1 protocol

The six xsmall, small and medium [Mitsume v1 releases](https://huggingface.co/collections/sizumita/mitsume-v1) ran through the same [upstream engine](https://github.com/sizumita/mitsume-engine/tree/9bbdb409ac4749560595121e464d598c6d1320fd). FP16 and MLX INT8/INT4 describe the distributed weights. The CPU runtime used its default Q8_0 setting and reported AVX2/FMA INT8 CharLM kernels for all six bundles. The two nano releases used [engine f847fa3](https://github.com/sizumita/mitsume-engine/tree/f847fa3803407d878577154d9ae4358c5994a6ba) with the same Q8_0 setting and a forward-only CharLM. These are Windows CPU results, not Apple MLX runtime measurements.

The [runner](../tools/run_mitsume.rs) clears the cache for each item and passes the original left context and the reading converted to hiragana to `GgmlRuntime::convert`. It requests five candidates, as in the upstream CLI, and records only the first, with no history or extra dictionaries. The separate `mitsume-ggml-eval` cross-check uses the same inputs plus `accepted_outputs` as `expected_output`; its Top-5 count in each run manifest is diagnostic only.

Correct/MiB counts `model.safetensors` alone. The bundled `lexicon.dict` and `english.dat` total 155.70 MiB for nano and 155.71 MiB for the larger models. The manifests include the sizes and hashes of both files, the configuration and vocabulary, and the total size of the five runtime files.

To reproduce, build from the HardBench root, then run the download, inference and scoring commands in the chosen `results/runs/mitsume_v1_*/run_manifest.json`:

```bash
git clone https://github.com/sizumita/mitsume-engine.git
# For nano, replace the checkout revision below with f847fa3803407d878577154d9ae4358c5994a6ba.
git -C mitsume-engine checkout 9bbdb409ac4749560595121e464d598c6d1320fd
git -C mitsume-engine submodule update --init --recursive
cp tools/run_mitsume.rs mitsume-engine/crates/mitsume-ggml/src/bin/
cargo build --manifest-path mitsume-engine/Cargo.toml --release --locked -p mitsume-ggml --bins
```

On Windows, use an x64 Visual Studio developer shell with `LINK=advapi32.lib` and `CL=/utf-8 /arch:AVX2`. This run used MSVC 19.44 with ggml's compiler cache disabled.

For the optional CLI cross-check, generate `afh-cli.json` from the benchmark root, then run `upstream_cli_cross_check.command` from the manifest. Only this diagnostic file contains the answer key.

```python
import json
from pathlib import Path

def rows(name):
    return [json.loads(line) for line in Path(name).read_text(encoding="utf-8").splitlines()]

items = []
for q, a in zip(rows("data/questions.jsonl"), rows("data/answer_key.jsonl"), strict=True):
    assert q["id"] == a["id"]
    reading = "".join(chr(ord(c) - 0x60) if "ァ" <= c <= "ヶ" else c for c in q["input"])
    items.append({"context_text": q["context_text"], "input": reading, "expected_output": a["accepted_outputs"]})
Path("afh-cli.json").write_text(json.dumps(items, ensure_ascii=False), encoding="utf-8")
```

## Genmai 90M v2.1.2 Core ML INT8

The [Apple Silicon runner](../tools/run_genmai_coreml.sh) builds `genmai-coreml` from [Genmai IME v2.0.0](https://github.com/subdiox/genmai-ime/tree/b39302c9770290839a3dcfc77bb3237f4f62e4fa) and installs the [v2.1.2 Core ML INT8 release](https://huggingface.co/subdiox/genmai-90M/tree/v2.1.2-coreml) from a pinned archive. The standalone Swift converter combines candidate ranking with a dictionary-constrained sentence decoder. Only the reading and left context enter conversion. The upstream progress counter receives empty answer lists; `tools/evaluate.py` scores the saved first choices separately against the real key.

Correct/MiB counts the three published weight files (`bank.bin`, `small.safetensors`, `lex.safetensors`) once, before installation: **102,143,834 bytes (97.41 MiB)**. The separate `relwords.bin` and `vocab.bin` tables bring the total to 97.65 MiB. The 93.93 MiB download ZIP and 172.06 MiB of installed weights are alternative representations, not additional weights. The [v1.0.0 dictionary](https://huggingface.co/datasets/subdiox/genmai-dictionary/tree/v1.0.0) adds 38.41 MiB. See the [run manifest](../results/runs/genmai_90m_v2_1_2_coreml_int8/run_manifest.json) for hashes and replay commands.

The [Apple M1 virtual runner](https://github.com/fangquinlan/KanaKanji-HardBench/actions/runs/52059858737) scored **333/400 (83.25%)**: 240/300 original and 93/100 added, with 312/400 canonical matches and 10.70% micro-CER. Reversing the order reproduced all 400 predictions. The [author’s M4 Pro run](https://github.com/fangquinlan/KanaKanji-HardBench/issues/2) reported 240/300 and 94/100. The leaderboard uses our run. The author reports repeated use of HardBench during development.

Compared with the archived Python converter, 373 predictions were identical, eight items became correct and eight became incorrect. The total stayed the same while the published weights shrank by 78.5%. Both the converter and the model changed, so this comparison does not isolate quantization.

### Archived Genmai 90M v2.0.0 (Python)

We ran the [standalone Python converter](https://huggingface.co/subdiox/genmai-90M/tree/v2.0.0) on CPU with its pinned [Genmai dictionary](https://huggingface.co/datasets/subdiox/genmai-dictionary/tree/c6dbdeef4d92af192362099a9dda463a1c85324c). The converter reads `context_text` and `input` from `data/questions.jsonl`. All readings fit its 19-character limit. A single model ranks up to 32 dictionary candidates and rescores up to six finalists. The scorer receives only the first choice. This result describes the Python converter, not the desktop IME.

The run scored **333/400 (83.25%)** on Fair Exact (241/300 original, 92/100 added), **313/400 (78.25%)** on Canonical Exact and **10.53%** micro-CER. Correct/MiB counts the entire 453.29 MiB `model.safetensors` file, including fixed lookup keys, and excludes the 34.23 MiB dictionary ZIP. See the [run manifest](../results/archive/genmai_90m_v2_0_0/run_manifest.json) for original hashes and PowerShell commands. The archived run is excluded from current rankings and aggregate statistics.

## Difficulty calibration and its limitation

The added round was selected from a 542-item candidate pool with equal aggregate weight assigned to Zenz v3.2 small, Jinen v2 small, and Shion v4.4 FP32. No family-specific error string was used as a positive selection target. Nevertheless, those three systems are calibration references rather than a fully unseen holdout; the other 44 systems were not involved in item selection.

The provisional single-spelling key produced 32/100 for each reference system. Anonymous review of unmatched strings then added legitimate modern spellings to 42 items, repaired 19 underdetermined prompts, and replaced five residual edge cases. Every changed prompt was inferred again for all 24 systems, and every saved prediction was rescored against the same final key. Final added-round scores became 70/100 for Zenz v3.2 small, 68/100 for Jinen v2 small, and 60/100 for Shion v4.4 FP32. The increase is intentionally disclosed: much of the provisional apparent difficulty came from an overly narrow answer key rather than conversion ability.

Two later user-supplied hosted-model outputs exposed four additional dictionary-attested surface variants: `乾期`, `間髪を容れず`, `詮無い`, and `滄海`. AFH-400 v3.3 adds these variants without changing any question text, then rescores all 26 preserved prediction sets. Decisions and sources are recorded in [`variant_decisions.v3.3.jsonl`](variant_decisions.v3.3.jsonl).

## Google Japanese Input protocol

Google Japanese Input 3.34.6260.0 was exercised through the real Windows TSF profile. The runner seeded the left context, entered the reading through physical-key-style romaji events in hiragana mode, pressed Space once, and captured the converted segment. It then cancelled the conversion with Escape, so benchmark candidates were not committed into learning history. This protocol measures first-conversion Top-1 and may differ from interactive candidate-list use.

## Wanxiang-deployed Zenz protocol

The Wanxiang entry reproduces the Zenz-derived model enabled in the inspected deployment snapshot (`2026.07.20.zenz32-depth15-hardmine-v2-alpha075`). It is an unofficial local fine-tune/interpolation, identified by the Q5_K_M artifact SHA-256 recorded in its [public run manifest](../results/runs/wanxiang_zenz32_depth15_hardmine_v2_alpha075_q5/run_manifest.json). Blind inference used the deployment tokenizer, GPT-2 pre-tokenizer override, NFKC-plus-hiragana reading normalization, 64-code-point left context, 126-code-point reading limit, `n_ctx=512`, and deterministic greedy decoding. The desktop UI's per-request timeout was not applied to the offline benchmark.

## Hosted-model reference

The leaderboard retains Astra Low as its hosted-model reference. It scored 390/400 overall and 100/100 on the added round. Earlier hosted submissions reached 99 or 100 on the added round, where the scores cluster at the ceiling.

| Review of Astra's 10 misses | Items | Finding |
|---|---|---|
| Reasonable alternatives | AFH-024, AFH-065, AFH-113 | `成果`, `校歌`, and `正史` match the supplied readings and fit their left contexts. The answer key lists `精華`, `工科`, and `青史`, respectively. |
| Ambiguous context and extra text | AFH-088, AFH-112 | The left contexts leave room for `正科` and `効果` alongside the intended `製菓` and `香火`. Astra returned `専科ではなく正科` and `効験ではなく効果`. |
| Correct term inside an explanation | AFH-110, AFH-276, AFH-286 | The responses ended with `商科`, `胚子`, and `家政`, respectively. Exact-match scoring compares the entire prediction string. |
| Conversion errors | AFH-037, AFH-094 | Astra missed `構成子` and `旋光`. On AFH-094, the returned `煎熬` is read `センゴウ`, while the input was `センコウ`. |

The [per-item score details](../results/runs/openai_6_2_astra_low/score_details.jsonl) record the full prediction and accepted answers for every item.

## Provenance labels

`official_upstream` means the tested artifact was published in the upstream model author's repository. `official_product` is used for the released Google desktop IME. `official_service_user_submission` identifies an official hosted model whose outputs were supplied by the benchmark owner; the original response and its hash are preserved, but service-side routing and settings were not independently attested. `unofficial_derivative` covers all local fine-tunes, merges, reconstructed checkpoints, and in-house continuations. Official provenance does not mean that an upstream author ran, submitted, verified, or endorsed the score. See [`../results/models.json`](../results/models.json).

## Reproducibility and known limitations

- The full public predictions and per-item score details for all 47 systems are included under `results/runs/`.
- Public answer keys make independent verification easy but also permit benchmark contamination; future serious comparisons should use a sealed holdout.
- Exact-match benchmarks cannot capture every stylistic preference. The accepted-output audit reduces, but cannot eliminate, this limitation.
- The benchmark emphasizes difficult disambiguation and orthography; it is not a frequency-weighted simulation of ordinary typing.
- This is an independent community benchmark and is not an official AJIMEE-Bench release.
