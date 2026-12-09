#!/usr/bin/env python3
"""Import a one-shot LLM response as an AFH-400 predictions JSONL file."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path


CURRENT_BENCHMARK = "AFH-400-v3.3"
COMPATIBLE_BENCHMARKS = {"AFH-400-v3.2", CURRENT_BENCHMARK}
EXPECTED_IDS = [f"AFH-{index:03d}" for index in range(1, 401)]


def extract_json(text: str) -> str:
    stripped = text.lstrip("\ufeff \t\r\n")
    if stripped.startswith("```"):
        lines = stripped.splitlines()
        if len(lines) < 3 or not lines[-1].strip().startswith("```"):
            raise ValueError("unterminated Markdown code fence")
        stripped = "\n".join(lines[1:-1]).strip()
    start = stripped.find("{")
    end = stripped.rfind("}")
    if start < 0 or end < start:
        raise ValueError("response does not contain a JSON object")
    return stripped[start : end + 1]


def parse_response(text: str) -> tuple[dict, list[str]]:
    candidate = extract_json(text)
    repairs: list[str] = []
    try:
        document = json.loads(candidate)
    except json.JSONDecodeError as original_error:
        repaired, count = re.subn(r"\\([\[\]])", r"\1", candidate)
        try:
            document = json.loads(repaired)
        except json.JSONDecodeError as error:
            # Recover a complete quoted prediction followed by a stray literal suffix.
            prefix = re.search(
                r'\{"id":"(AFH-\d{3})","prediction":"(?:[^"\\]|\\.)*"$',
                repaired[:error.pos],
            )
            suffix = ".replace"
            end = error.pos + len(suffix)
            if not prefix or repaired[error.pos:end] != suffix or repaired[end:end + 1] != "}":
                raise original_error
            document = json.loads(repaired[:error.pos] + repaired[end:])
            repairs.append(f"{prefix[1]}: removed stray .replace after the quoted prediction")
        if count:
            repairs.insert(0, f"removed {count} Markdown escape(s) before square brackets")
    if not isinstance(document, dict):
        raise ValueError("top-level response must be a JSON object")
    return document, repairs


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--metadata", type=Path)
    parser.add_argument("--model-id", required=True)
    parser.add_argument("--display-name", required=True)
    args = parser.parse_args()

    raw_bytes = args.input.read_bytes()
    document, repairs = parse_response(raw_bytes.decode("utf-8-sig"))
    if document.get("benchmark") not in COMPATIBLE_BENCHMARKS:
        raise ValueError(
            f"benchmark must be one of {sorted(COMPATIBLE_BENCHMARKS)!r}, "
            f"got {document.get('benchmark')!r}"
        )
    predictions = document.get("predictions")
    if not isinstance(predictions, list):
        raise ValueError("predictions must be an array")
    ids = [row.get("id") for row in predictions if isinstance(row, dict)]
    if len(ids) != len(predictions) or ids != EXPECTED_IDS:
        missing = sorted(set(EXPECTED_IDS) - set(ids))
        extra = sorted(set(ids) - set(EXPECTED_IDS))
        raise ValueError(
            "prediction IDs/order must be exactly AFH-001..AFH-400; "
            f"rows={len(predictions)}, missing={missing}, extra={extra}"
        )
    for row in predictions:
        if set(row) != {"id", "prediction"} or not isinstance(row["prediction"], str):
            raise ValueError(f"{row.get('id')}: expected only string fields id and prediction")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        "".join(
            json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n"
            for row in predictions
        ),
        encoding="utf-8",
    )
    metadata = {
        "schema_version": 1,
        "submitted_benchmark": document["benchmark"],
        "scored_release": CURRENT_BENCHMARK,
        "model_id": args.model_id,
        "display_name": args.display_name,
        "submission_file": args.input.name,
        "submission_sha256": hashlib.sha256(raw_bytes).hexdigest(),
        "prediction_count": len(predictions),
        "syntax_repairs": repairs,
        "prediction_text_modified": False,
        "identity_attestation": "submitter-supplied label; service-side routing was not independently verified",
    }
    if args.metadata:
        args.metadata.parent.mkdir(parents=True, exist_ok=True)
        args.metadata.write_text(
            json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
    print(json.dumps(metadata, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
