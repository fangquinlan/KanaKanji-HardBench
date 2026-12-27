#!/usr/bin/env python3
"""Verify byte-addressed release artifacts in the working tree or Git index."""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ARTIFACTS = {
    "questions_sha256": "data/questions.jsonl",
    "answer_key_sha256": "data/answer_key.jsonl",
    "master_sha256": "data/master.jsonl",
    "round2_selection_report_sha256": "methodology/round2_selection_report.json",
    "variant_decisions_sha256": "methodology/variant_decisions.v3.1.jsonl",
    "second_audit_decisions_sha256": "methodology/variant_decisions.v3.2.jsonl",
    "third_audit_decisions_sha256": "methodology/variant_decisions.v3.3.jsonl",
    "leaderboard_json_sha256": "results/leaderboard.json",
    "leaderboard_csv_sha256": "results/leaderboard.csv",
    "validation_sha256": "methodology/validation.json",
    "anonymous_variant_packet_sha256": "methodology/anonymous_variant_packet.v3.2.jsonl",
    "anonymous_linguistic_audit_sha256": "methodology/anonymous_variant_audit.v3.2.jsonl",
    "google_predictions_sha256": "results/runs/google_japanese_input_3_34_6260/predictions.jsonl",
    "google_run_manifest_sha256": "methodology/google_run_manifest.json",
    "openai_6_2_astra_raw_submission_sha256": "results/runs/openai_6_2_astra_low/raw_response.md",
    "openai_6_2_astra_predictions_sha256": "results/runs/openai_6_2_astra_low/predictions.jsonl",
    "openai_6_2_astra_submission_metadata_sha256": "results/runs/openai_6_2_astra_low/submission.json",
    "wanxiang_zenz_predictions_sha256": "results/runs/wanxiang_zenz32_depth15_hardmine_v2_alpha075_q5/predictions.jsonl",
    "wanxiang_zenz_run_manifest_sha256": "results/runs/wanxiang_zenz32_depth15_hardmine_v2_alpha075_q5/run_manifest.json",
    "zenz_v3_2_predictions_sha256": "results/runs/zenz_v3_2_small_q5/predictions.jsonl",
    "zenz_v3_2_run_manifest_sha256": "results/runs/zenz_v3_2_small_q5/run_manifest.json",
    "zenz_v3_1_predictions_sha256": "results/runs/zenz_v3_1_small_q5/predictions.jsonl",
    "zenz_v3_1_run_manifest_sha256": "results/runs/zenz_v3_1_small_q5/run_manifest.json",
    "nagamochi_v1_stage1_bf16_predictions_sha256": "results/runs/nagamochi_v1_stage1_bf16/predictions.jsonl",
    "nagamochi_v1_stage1_bf16_run_manifest_sha256": "results/runs/nagamochi_v1_stage1_bf16/run_manifest.json",
    "nagamochi_v1_stage2_bf16_predictions_sha256": "results/runs/nagamochi_v1_stage2_bf16/predictions.jsonl",
    "nagamochi_v1_stage2_bf16_run_manifest_sha256": "results/runs/nagamochi_v1_stage2_bf16/run_manifest.json",
    "nagamochi_v1_stage2_q5_predictions_sha256": "results/runs/nagamochi_v1_stage2_q5/predictions.jsonl",
    "nagamochi_v1_stage2_q5_run_manifest_sha256": "results/runs/nagamochi_v1_stage2_q5/run_manifest.json",
    "azkkc_runner_sha256": "tools/run_nagamochi_azkkc.swift",
    "azkkc_build_sha256": "tools/run_nagamochi_azkkc.sh",
    "azkkc_dictionary_predictions_sha256": "methodology/azkkc_dictionary_predictions.jsonl",
    "mitsume_runner_sha256": "tools/run_mitsume.rs",
    "zenz_hf_runner_sha256": "tools/run_zenz_hf.py",
    "zenz_v3_2_small_bf16_predictions_sha256": "results/runs/zenz_v3_2_small_bf16/predictions.jsonl",
    "zenz_v3_2_small_bf16_run_manifest_sha256": "results/runs/zenz_v3_2_small_bf16/run_manifest.json",
    "zenz_v3_2_xsmall_bf16_predictions_sha256": "results/runs/zenz_v3_2_xsmall_bf16/predictions.jsonl",
    "zenz_v3_2_xsmall_bf16_run_manifest_sha256": "results/runs/zenz_v3_2_xsmall_bf16/run_manifest.json",
    "genmai_coreml_runner_sha256": "tools/run_genmai_coreml.sh",
    "genmai_90m_v2_1_2_coreml_int8_predictions_sha256": "results/runs/genmai_90m_v2_1_2_coreml_int8/predictions.jsonl",
    "genmai_90m_v2_1_2_coreml_int8_run_manifest_sha256": "results/runs/genmai_90m_v2_1_2_coreml_int8/run_manifest.json",
    "genmai_90m_v2_0_0_predictions_sha256": "results/archive/genmai_90m_v2_0_0/predictions.jsonl",
    "genmai_90m_v2_0_0_run_manifest_sha256": "results/archive/genmai_90m_v2_0_0/run_manifest.json",
    "zenz_v3_5_xsmall_q8_predictions_sha256": "results/runs/zenz_v3_5_xsmall_q8/predictions.jsonl",
    "zenz_v3_5_xsmall_q8_run_manifest_sha256": "results/runs/zenz_v3_5_xsmall_q8/run_manifest.json",
}
for variant in ("stage1_q5", "stage1_q5_azkkc", "stage2_q5_azkkc"):
    model_id = f"nagamochi_v1_{variant}"
    ARTIFACTS[f"{model_id}_predictions_sha256"] = f"results/runs/{model_id}/predictions.jsonl"
    ARTIFACTS[f"{model_id}_run_manifest_sha256"] = f"results/runs/{model_id}/run_manifest.json"
for variant in (
    "nano_fp16", "nano_mlx_int8", "xsmall_fp16", "xsmall_mlx_int8", "small_fp16", "small_mlx_int8", "medium_fp16", "medium_mlx_int4",
):
    model_id = f"mitsume_v1_{variant}"
    ARTIFACTS[f"{model_id}_predictions_sha256"] = f"results/runs/{model_id}/predictions.jsonl"
    ARTIFACTS[f"{model_id}_run_manifest_sha256"] = f"results/runs/{model_id}/run_manifest.json"

for model_id in ("sweet_zenz_v1_2_small_q8", "sweet_zenz_v1_2_xsmall_q8", "daifuku_prototype_v1_ctx256_iq4_xs"):
    ARTIFACTS[f"{model_id}_predictions_sha256"] = f"results/runs/{model_id}/predictions.jsonl"
    ARTIFACTS[f"{model_id}_run_manifest_sha256"] = f"results/runs/{model_id}/run_manifest.json"


def staged_bytes(relative_path: str) -> bytes:
    return subprocess.check_output(
        ["git", "-C", str(ROOT), "show", f":{relative_path}"], stderr=subprocess.DEVNULL
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--staged", action="store_true", help="verify bytes in the Git index")
    args = parser.parse_args()
    read = staged_bytes if args.staged else lambda path: (ROOT / path).read_bytes()
    manifest = json.loads(read("methodology/release_manifest.json").decode("utf-8"))
    failures = []
    for key, relative_path in ARTIFACTS.items():
        actual = hashlib.sha256(read(relative_path)).hexdigest()
        expected = manifest.get(key)
        if actual != expected:
            failures.append({"key": key, "path": relative_path, "expected": expected, "actual": actual})
    result = {
        "ok": not failures,
        "source": "git-index" if args.staged else "working-tree",
        "release": manifest["release"],
        "artifacts_checked": len(ARTIFACTS),
        "failures": failures,
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if failures:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
