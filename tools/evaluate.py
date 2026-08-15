#!/usr/bin/env python3
"""Score any AFH JSONL split with accepted-variant exact match and CER."""

from __future__ import annotations

import argparse
import collections
import json
import unicodedata
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def read_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def nfc(value: str) -> str:
    return unicodedata.normalize("NFC", value)


def nfkc(value: str) -> str:
    return unicodedata.normalize("NFKC", value)


def distance(left: str, right: str) -> int:
    previous = list(range(len(right) + 1))
    for row, left_char in enumerate(left, 1):
        current = [row]
        for column, right_char in enumerate(right, 1):
            current.append(
                min(
                    current[-1] + 1,
                    previous[column] + 1,
                    previous[column - 1] + (left_char != right_char),
                )
            )
        previous = current
    return previous[-1]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("predictions", type=Path)
    parser.add_argument("--questions", type=Path, default=ROOT / "data" / "questions.jsonl")
    parser.add_argument("--answers", type=Path, default=ROOT / "data" / "answer_key.jsonl")
    parser.add_argument("--details", type=Path)
    parser.add_argument("--result", type=Path)
    args = parser.parse_args()

    questions = read_jsonl(args.questions)
    answers = read_jsonl(args.answers)
    predictions = read_jsonl(args.predictions)
    expected_ids = [row["id"] for row in questions]
    if not expected_ids or len(set(expected_ids)) != len(expected_ids):
        raise ValueError("questions must contain one or more unique IDs")
    if [row["id"] for row in answers] != expected_ids:
        raise ValueError("answer key IDs/order do not match questions")
    if [row["id"] for row in predictions] != expected_ids:
        raise ValueError("prediction IDs/order do not match questions")

    details: list[dict] = []
    categories = collections.defaultdict(lambda: {"items": 0, "fair_exact": 0})
    fair_exact = canonical_exact = nfkc_exact = 0
    edit_total = reference_chars = 0
    for question, answer, prediction_row in zip(questions, answers, predictions, strict=True):
        prediction = prediction_row.get("prediction")
        if not isinstance(prediction, str):
            raise ValueError(f"{question['id']}: prediction is not a string")
        accepted = answer["accepted_outputs"]
        prediction_nfc = nfc(prediction)
        accepted_nfc = [nfc(value) for value in accepted]
        exact = prediction_nfc in accepted_nfc
        canonical = prediction_nfc == nfc(answer.get("canonical_output", accepted[0]))
        compatibility = nfkc(prediction) in {nfkc(value) for value in accepted}
        distances = [distance(prediction_nfc, value) for value in accepted_nfc]
        best_index = min(range(len(distances)), key=distances.__getitem__)
        fair_exact += exact
        canonical_exact += canonical
        nfkc_exact += compatibility
        edit_total += distances[best_index]
        reference_chars += max(1, len(accepted_nfc[best_index]))
        category = question["category"]
        categories[category]["items"] += 1
        categories[category]["fair_exact"] += exact
        details.append(
            {
                "id": question["id"],
                "category": category,
                "prediction": prediction,
                "canonical_output": answer.get("canonical_output", accepted[0]),
                "accepted_outputs": accepted,
                "fair_exact": exact,
                "canonical_exact": canonical,
                "nfkc_exact": compatibility,
                "min_edit_distance": distances[best_index],
            }
        )

    result = {
        "schema_version": 1,
        "items": len(questions),
        "fair_exact": fair_exact,
        "fair_exact_accuracy": fair_exact / len(questions),
        "canonical_exact": canonical_exact,
        "canonical_exact_accuracy": canonical_exact / len(questions),
        "nfkc_exact": nfkc_exact,
        "nfkc_exact_accuracy": nfkc_exact / len(questions),
        "micro_cer": edit_total / reference_chars,
        "edit_distance_total": edit_total,
        "reference_characters": reference_chars,
        "category_scores": {
            name: {**values, "accuracy": values["fair_exact"] / values["items"]}
            for name, values in sorted(categories.items())
        },
    }
    if args.details:
        args.details.parent.mkdir(parents=True, exist_ok=True)
        args.details.write_text(
            "".join(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n" for row in details),
            encoding="utf-8",
        )
    if args.result:
        args.result.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
