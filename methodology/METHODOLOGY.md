# Methodology

## Scope

AFH-400 v3.3 evaluates Japanese kana-kanji conversion as an exact Top-1 task. Each item supplies a short left context and a katakana reading. A system must return only the surface string corresponding to the reading; the context itself is not part of the answer.

All 400 published `suffix_text` values are empty. AFH-400 therefore measures left-context conversion only. In particular, its Zenz v3.2 row does **not** measure the model's `U+EE07` right-context feature and must not be presented as a full bidirectional-context evaluation.

The release contains one unscored example and 400 scored items. Items AFH-001–300 were frozen from AFH-300 v2.2. AFH-301–400 form a separately authored round with 25 contextual homophones, 25 idiomatic phrases, 15 orthographic verbs, 20 phrase-segmentation items, and 15 predicate-collocation items. Their left contexts contain 2–9 Unicode code points.

## Scoring

Predictions and accepted outputs are normalized to Unicode NFC. An item is correct if the entire prediction exactly equals any string in its predeclared `accepted_outputs` list. The primary score is the number correct out of 400. Micro character error rate is used only to order equal exact scores.

## Zenz v3.2 reproducibility retest (2026-08-24)

Zenz v3.2 small Q5_K_M was rerun with the prompt order recommended for Zenz v3: `U+EE02 + left_context[-40:] + U+EE00 + katakana_input + U+EE01`. Deterministic greedy decoding used the official azooKey llama.cpp fork at tag `b4846` on its AVX2 CPU backend. The rerun scored **152/400 (38.0%)**, split as 84/300 on the original set and 68/100 on the added round. It reproduced 380 of the previously published 400 prediction strings; eight previously wrong items became correct and three previously correct items became wrong, for a net gain of five.

The controlled Zenz v3.1 small Q5_K_M rerun scored **172/400 (43.0%)** under the same runtime and prompt, split as 100/300 and 72/100. Its leaderboard row was refreshed as well. Thus backend drift explains part, but not most, of the v3.1/v3.2 gap on this left-only benchmark. Artifact hashes and the full protocol are recorded in the [v3.1](../results/runs/zenz_v3_1_small_q5/run_manifest.json) and [v3.2](../results/runs/zenz_v3_2_small_q5/run_manifest.json) run manifests.

The converter repository's standalone `zenz_evaluate` helper is not used here: at the inspected revision it constructs the legacy input-before-context prompt and does not incorporate `right_context`. The benchmark runner keeps prompt construction explicit in [`tools/run_zenz_server.py`](../tools/run_zenz_server.py).

## Nagamochi v1 protocol

Nagamochi Stage 1 and Stage 2 BF16 ran with PyTorch and the upstream RWKV-7 implementation. Stage 2 Q5_K_M ran with llama.cpp and the GGUF's embedded tokenizer. All three runs used the `v3-left` prompt above, with no BOS token and a fresh model state for each item. The two tokenizers produced identical prompt token IDs for all 400 items. Greedy decoding used a 32-token cap, and all outputs reached EOS. The [Stage 1 BF16](../results/runs/nagamochi_v1_stage1_bf16/run_manifest.json), [Stage 2 BF16](../results/runs/nagamochi_v1_stage2_bf16/run_manifest.json), and [Stage 2 Q5_K_M](../results/runs/nagamochi_v1_stage2_q5/run_manifest.json) manifests record the exact revisions, hashes, and replay commands.

## Difficulty calibration and its limitation

The added round was selected from a 542-item candidate pool with equal aggregate weight assigned to Zenz v3.2 small, Jinen v2 small, and Shion v4.4 FP32. No family-specific error string was used as a positive selection target. Nevertheless, those three systems are calibration references rather than a fully unseen holdout; the other 26 systems were not involved in item selection.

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

- The full public predictions and per-item score details for all 29 systems are included under `results/runs/`.
- Public answer keys make independent verification easy but also permit benchmark contamination; future serious comparisons should use a sealed holdout.
- Exact-match benchmarks cannot capture every stylistic preference. The accepted-output audit reduces, but cannot eliminate, this limitation.
- The benchmark emphasizes difficult disambiguation and orthography; it is not a frequency-weighted simulation of ordinary typing.
- This is an independent community benchmark and is not an official AJIMEE-Bench release.
