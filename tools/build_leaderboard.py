#!/usr/bin/env python3
"""Build provenance-enriched machine-readable and Markdown leaderboards."""

from __future__ import annotations

import csv
import hashlib
import json
import statistics
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
BYTES_PER_MIB = 1024**2
ASTRA_MODEL_ID = "openai_6_2_astra_low"
ASTRA_SCORE_NOTE = (
    "‡ Astra scored 100/100 on the added round. A review of the 10 misses found "
    "3 reasonable alternatives to the answer key, 2 cases combining ambiguous context "
    "with an overlong answer, 3 cases where the correct term appeared inside an explanation, "
    "and 2 conversion errors."
)


def read_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def format_size_efficiency(row: dict) -> str:
    size = row.get("model_size_bytes")
    if size is None:
        return "—"
    return f"{row['correct_per_mib']:.2f} ({size / BYTES_PER_MIB:.2f} MiB)"


def format_score_marker(row: dict) -> str:
    return " ‡" if row["model_id"] == ASTRA_MODEL_ID else ""


def main() -> None:
    board = json.loads((RESULTS / "leaderboard.json").read_text(encoding="utf-8"))
    metadata_document = json.loads((RESULTS / "models.json").read_text(encoding="utf-8"))
    metadata = {row["model_id"]: row for row in metadata_document["models"]}
    previous = {row["model_id"]: row for row in board["models"]}
    run_dirs = sorted(path for path in (RESULTS / "runs").iterdir() if path.is_dir())
    run_ids = {path.name for path in run_dirs}
    if run_ids != set(metadata):
        raise RuntimeError(
            f"model metadata mismatch: missing={sorted(run_ids-set(metadata))}, "
            f"extra={sorted(set(metadata)-run_ids)}"
        )

    enriched = []
    all_details: dict[str, list[dict]] = {}
    for run_dir in run_dirs:
        model_id = run_dir.name
        meta = metadata[model_id]
        old = previous.get(model_id, {})
        score = json.loads((run_dir / "score.json").read_text(encoding="utf-8"))
        details = read_jsonl(run_dir / "score_details.jsonl")
        if len(details) != 400:
            raise RuntimeError(f"{model_id}: expected 400 score details")
        all_details[model_id] = details
        base_exact = sum(row["fair_exact"] for row in details[:300])
        round2_exact = sum(row["fair_exact"] for row in details[300:])
        display_name = old.get("display_name", meta.get("display_name"))
        family = old.get("family", meta.get("family"))
        calibrator = old.get("calibrator", meta.get("calibrator", False))
        if not display_name or not family:
            raise RuntimeError(f"{model_id}: display_name/family metadata is missing")
        model_size = meta.get("model_size_bytes")
        enriched.append(
            {
                "model_id": model_id,
                "display_name": display_name,
                "family": family,
                "calibrator": calibrator,
                "exact_400": score["fair_exact"],
                "accuracy_400": score["fair_exact_accuracy"],
                "base_exact_300": base_exact,
                "round2_exact_100": round2_exact,
                "round2_accuracy": round2_exact / 100,
                "micro_cer": score["micro_cer"],
                "category_scores": score["category_scores"],
                "official": meta["official"],
                "provenance_status": meta["provenance_status"],
                "source_url": meta.get("source_url"),
                "provenance_note": meta["note"],
                "model_size_bytes": model_size,
                "correct_per_mib": (
                    score["fair_exact"] * BYTES_PER_MIB / model_size
                    if model_size is not None else None
                ),
            }
        )
    enriched.sort(key=lambda row: (-row["exact_400"], row["micro_cer"], row["model_id"]))
    for rank, row in enumerate(enriched, 1):
        row["rank"] = rank

    category_summary = {}
    category_names = sorted(enriched[0]["category_scores"])
    for category in category_names:
        accuracies = [row["category_scores"][category]["accuracy"] for row in enriched]
        category_summary[category] = {
            "items": enriched[0]["category_scores"][category]["items"],
            "mean_accuracy": statistics.mean(accuracies),
            "median_accuracy": statistics.median(accuracies),
            "best_accuracy": max(accuracies),
        }
    exact_scores = [row["exact_400"] for row in enriched]
    round2_scores = [row["round2_exact_100"] for row in enriched]
    per_item_correct = [
        sum(all_details[model_id][index]["fair_exact"] for model_id in all_details)
        for index in range(400)
    ]
    difficulty = {
        "median_score_400": statistics.median(exact_scores),
        "best_score_400": max(exact_scores),
        "median_round2_score_100": statistics.median(round2_scores),
        "all_systems_wrong_items": sum(value == 0 for value in per_item_correct),
        "all_systems_correct_items": sum(value == len(enriched) for value in per_item_correct),
        "category_summary": category_summary,
    }
    output = {
        **board,
        "release": "AFH-400 v3.3",
        "questions_sha256": sha256(ROOT / "data" / "questions.jsonl"),
        "answer_key_sha256": sha256(ROOT / "data" / "answer_key.jsonl"),
        "system_count": len(enriched),
        "difficulty": difficulty,
        "provenance_definition": metadata_document["official_definition"],
        "models": enriched,
    }
    (RESULTS / "leaderboard.json").write_text(
        json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    fields = [
        "rank", "model_id", "display_name", "family", "official", "provenance_status",
        "source_url", "exact_400", "accuracy_400", "round2_exact_100", "base_exact_300",
        "micro_cer", "calibrator", "model_size_bytes", "correct_per_mib",
    ]
    with (RESULTS / "leaderboard.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for row in enriched:
            writer.writerow({field: row.get(field) for field in fields})

    labels = {
        "official_upstream": "Official upstream",
        "official_product": "Official product",
        "official_service_user_submission": "Official service · user-supplied run",
        "unofficial_derivative": "⚠️ **Unofficial / experimental**",
    }

    def render_table(rows: list[dict], *, rerank: bool = False) -> list[str]:
        table = [
            "| Rank | Model | Family | Provenance | AFH-400 | Added 100 | Prior 300 | Correct/MiB |",
            "|---:|---|---|---|---:|---:|---:|---:|",
        ]
        for index, row in enumerate(rows, 1):
            name = row["display_name"]
            if row.get("source_url"):
                name = f"[{name}]({row['source_url']})"
            if row["calibrator"]:
                name += " †"
            rank = index if rerank else row["rank"]
            table.append(
                f"| {rank} | {name} | {row['family']} | {labels[row['provenance_status']]} | "
                f"{row['exact_400']}/400 ({row['accuracy_400']:.2%}){format_score_marker(row)} | "
                f"{row['round2_exact_100']}/100 | "
                f"{row['base_exact_300']}/300 | {format_size_efficiency(row)} |"
            )
        return table

    official = [row for row in enriched if row["official"]]
    lines = [
        f"# {output['release']} Leaderboard",
        "",
        "[English](../README.md) · [简体中文](../README.zh-CN.md) · [日本語](../README.ja.md)",
        "",
        "Scoring: NFC-normalized exact Top-1 match against every accepted output. Ties are ordered by micro-CER.",
        "",
        "**Correct/MiB** divides the AFH-400 correct count by the published weight file size in MiB (1,048,576 bytes). Larger values indicate more correct answers per MiB. File sources are listed in [`models.json`](models.json).",
        "The ratio excludes the default dictionary for [Nagamochi + azooKey](../methodology/METHODOLOGY.md#nagamochi-with-azookey) (30.78 MiB), the [Genmai](../methodology/METHODOLOGY.md#genmai-90m-v212-core-ml-int8) dictionary (38.41 MiB), and the bundled dictionaries for [Mitsume](../methodology/METHODOLOGY.md#mitsume-v1-protocol) (155.70–155.71 MiB). Mitsume labels describe the published weights.",
        "",
        f"## Official systems ({len(official)})",
        "",
        *render_table(official, rerank=True),
        "",
        f"{ASTRA_SCORE_NOTE} [Item review](../methodology/METHODOLOGY.md#hosted-model-reference).",
        "",
        "<details>",
        f"<summary>Show all {len(enriched)} systems, including unofficial / experimental entries</summary>",
        "",
        *render_table(enriched),
        "",
        "</details>",
    ]
    lines.extend(
        [
            "",
            "**Official** describes artifact provenance only; upstream authors did not submit or endorse these scores.",
            "",
            "**⚠️ Unofficial / experimental** includes local fine-tunes, merges, reconstructed checkpoints, and in-house continuations. See [`models.json`](models.json) for itemized provenance.",
            "",
            f"† Zenz v3.2 small, Jinen v2 small, and Shion v4.4 FP32 were used as equally weighted reference families during aggregate difficulty calibration of the added 100 items. The other {len(enriched) - 3} systems were not used for selection.",
            "",
            "Hosted-model rows marked as user-supplied preserve the submitted outputs and file hashes, but the benchmark runner did not independently attest service-side model routing or reasoning settings.",
            "",
        ]
    )
    (RESULTS / "LEADERBOARD.md").write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
