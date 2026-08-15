#!/usr/bin/env python3
"""Build provenance-enriched machine-readable and Markdown leaderboards."""

from __future__ import annotations

import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"


def main() -> None:
    board = json.loads((RESULTS / "leaderboard.json").read_text(encoding="utf-8"))
    metadata_document = json.loads((RESULTS / "models.json").read_text(encoding="utf-8"))
    metadata = {row["model_id"]: row for row in metadata_document["models"]}
    ids = {row["model_id"] for row in board["models"]}
    if ids != set(metadata):
        raise RuntimeError(f"model metadata mismatch: missing={sorted(ids-set(metadata))}, extra={sorted(set(metadata)-ids)}")

    enriched = []
    for row in board["models"]:
        meta = metadata[row["model_id"]]
        enriched.append(
            {
                **row,
                "official": meta["official"],
                "provenance_status": meta["provenance_status"],
                "source_url": meta.get("source_url"),
                "provenance_note": meta["note"],
            }
        )
    output = {**board, "provenance_definition": metadata_document["official_definition"], "models": enriched}
    (RESULTS / "leaderboard.json").write_text(
        json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    fields = [
        "rank", "model_id", "display_name", "family", "official", "provenance_status",
        "source_url", "exact_400", "accuracy_400", "round2_exact_100", "base_exact_300",
        "micro_cer", "calibrator",
    ]
    with (RESULTS / "leaderboard.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for row in enriched:
            writer.writerow({field: row.get(field) for field in fields})

    lines = [
        "# AFH-400 v3.2 Leaderboard",
        "",
        "[English](../README.md) · [简体中文](../README.zh-CN.md) · [日本語](../README.ja.md)",
        "",
        "Scoring: NFC-normalized exact Top-1 match against every accepted output. Ties are ordered by micro-CER.",
        "",
        "| Rank | Model | Family | Provenance | AFH-400 | Added 100 | Prior 300 |",
        "|---:|---|---|---|---:|---:|---:|",
    ]
    labels = {
        "official_upstream": "Official upstream",
        "official_product": "Official product",
        "unofficial_derivative": "⚠️ **Unofficial / experimental**",
    }
    for row in enriched:
        name = row["display_name"]
        if row.get("source_url"):
            name = f"[{name}]({row['source_url']})"
        if row["calibrator"]:
            name += " †"
        lines.append(
            f"| {row['rank']} | {name} | {row['family']} | {labels[row['provenance_status']]} | "
            f"{row['exact_400']}/400 ({row['accuracy_400']:.1%}) | {row['round2_exact_100']}/100 | "
            f"{row['base_exact_300']}/300 |"
        )
    lines.extend(
        [
            "",
            "**Official** describes artifact provenance only; upstream authors did not submit or endorse these scores.",
            "",
            "**⚠️ Unofficial / experimental** includes local fine-tunes, merges, reconstructed checkpoints, and in-house continuations. See [`models.json`](models.json) for itemized provenance.",
            "",
            "† Zenz v3.2 small, Jinen v2 small, and Shion v4.4 FP32 were used as equally weighted reference families during aggregate difficulty calibration of the added 100 items. The other 21 systems were not used for selection.",
            "",
        ]
    )
    (RESULTS / "LEADERBOARD.md").write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
