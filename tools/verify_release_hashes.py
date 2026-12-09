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
    "gemini_3_1_raw_submission_sha256": "results/runs/gemini_3_1_pro_high/raw_response.md",
    "gemini_3_1_predictions_sha256": "results/runs/gemini_3_1_pro_high/predictions.jsonl",
    "gemini_3_1_submission_metadata_sha256": "results/runs/gemini_3_1_pro_high/submission.json",
    "gemini_3_7_raw_submission_sha256": "results/runs/gemini_3_7_flash_high/raw_response.md",
    "gemini_3_7_predictions_sha256": "results/runs/gemini_3_7_flash_high/predictions.jsonl",
    "gemini_3_7_submission_metadata_sha256": "results/runs/gemini_3_7_flash_high/submission.json",
    "openai_6_2_astra_raw_submission_sha256": "results/runs/openai_6_2_astra_low/raw_response.md",
    "openai_6_2_astra_predictions_sha256": "results/runs/openai_6_2_astra_low/predictions.jsonl",
    "openai_6_2_astra_submission_metadata_sha256": "results/runs/openai_6_2_astra_low/submission.json",
    "gemini_neon_raw_submission_sha256": "results/runs/gemini_neon_high/raw_response.md",
    "gemini_neon_predictions_sha256": "results/runs/gemini_neon_high/predictions.jsonl",
    "gemini_neon_submission_metadata_sha256": "results/runs/gemini_neon_high/submission.json",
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
}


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
