#!/usr/bin/env python3
"""Validate the public AFH-400 snapshot, scores, provenance, and release hashes."""

from __future__ import annotations

import hashlib
import json
import re
import unicodedata
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def read_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    questions_path = ROOT / "data" / "questions.jsonl"
    answers_path = ROOT / "data" / "answer_key.jsonl"
    master_path = ROOT / "data" / "master.jsonl"
    questions = read_jsonl(questions_path)
    answers = read_jsonl(answers_path)
    master = read_jsonl(master_path)
    expected_ids = [f"AFH-{index:03d}" for index in range(1, 401)]
    for name, rows in (("questions", questions), ("answers", answers), ("master", master)):
        if [row["id"] for row in rows] != expected_ids:
            raise RuntimeError(f"{name}: IDs/order do not match AFH-001..AFH-400")
    for answer in answers:
        accepted = answer["accepted_outputs"]
        if not accepted or len(accepted) != len(set(accepted)):
            raise RuntimeError(f"{answer['id']}: invalid accepted_outputs")
        if answer["canonical_output"] != accepted[0]:
            raise RuntimeError(f"{answer['id']}: canonical output is not first")

    manifest = json.loads((ROOT / "methodology" / "release_manifest.json").read_text(encoding="utf-8"))
    expected_hashes = {
        "questions_sha256": sha256(questions_path),
        "answer_key_sha256": sha256(answers_path),
        "master_sha256": sha256(master_path),
    }
    for key, actual in expected_hashes.items():
        if manifest[key] != actual:
            raise RuntimeError(f"{key} mismatch: {actual} != {manifest[key]}")
    published_hashes = {
        "round2_selection_report_sha256": ROOT / "methodology" / "round2_selection_report.json",
        "variant_decisions_sha256": ROOT / "methodology" / "variant_decisions.v3.1.jsonl",
        "second_audit_decisions_sha256": ROOT / "methodology" / "variant_decisions.v3.2.jsonl",
        "leaderboard_json_sha256": ROOT / "results" / "leaderboard.json",
        "leaderboard_csv_sha256": ROOT / "results" / "leaderboard.csv",
        "validation_sha256": ROOT / "methodology" / "validation.json",
        "anonymous_variant_packet_sha256": ROOT / "methodology" / "anonymous_variant_packet.v3.2.jsonl",
        "anonymous_linguistic_audit_sha256": ROOT / "methodology" / "anonymous_variant_audit.v3.2.jsonl",
        "google_predictions_sha256": ROOT / "results" / "runs" / "google_japanese_input_3_34_6260" / "predictions.jsonl",
        "google_run_manifest_sha256": ROOT / "methodology" / "google_run_manifest.json",
    }
    for key, path in published_hashes.items():
        if manifest[key] != sha256(path):
            raise RuntimeError(f"{key} does not match {path.relative_to(ROOT)}")
    for relative_path in manifest["publication_snapshot"].values():
        if not (ROOT / relative_path).is_file():
            raise RuntimeError(f"publication manifest points to missing file: {relative_path}")

    board = json.loads((ROOT / "results" / "leaderboard.json").read_text(encoding="utf-8"))
    models_doc = json.loads((ROOT / "results" / "models.json").read_text(encoding="utf-8"))
    models = {row["model_id"]: row for row in models_doc["models"]}
    if board["system_count"] != 24 or len(board["models"]) != 24 or set(models) != {row["model_id"] for row in board["models"]}:
        raise RuntimeError("24-system leaderboard/model inventory mismatch")
    if any(row["model_id"] == "ime_seq2seq_48m_cp2000_q5" for row in board["models"]):
        raise RuntimeError("excluded zero-score model is present")
    for row in board["models"]:
        meta = models[row["model_id"]]
        if row["official"] != meta["official"] or row["provenance_status"] != meta["provenance_status"]:
            raise RuntimeError(f"{row['model_id']}: provenance mismatch")
        if meta["official"] and not meta.get("source_url"):
            raise RuntimeError(f"{row['model_id']}: official entry lacks a source URL")

    answer_map = {
        row["id"]: {unicodedata.normalize("NFC", value) for value in row["accepted_outputs"]}
        for row in answers
    }
    score_map = {row["model_id"]: row["exact_400"] for row in board["models"]}
    run_root = ROOT / "results" / "runs"
    run_dirs = sorted(path for path in run_root.iterdir() if path.is_dir())
    if len(run_dirs) != 24 or {path.name for path in run_dirs} != set(score_map):
        raise RuntimeError("run directory inventory mismatch")
    for run_dir in run_dirs:
        predictions = read_jsonl(run_dir / "predictions.jsonl")
        details = read_jsonl(run_dir / "score_details.jsonl")
        score = json.loads((run_dir / "score.json").read_text(encoding="utf-8"))
        if [row["id"] for row in predictions] != expected_ids or [row["id"] for row in details] != expected_ids:
            raise RuntimeError(f"{run_dir.name}: invalid prediction/detail IDs")
        exact = sum(
            unicodedata.normalize("NFC", row["prediction"]) in answer_map[row["id"]]
            for row in predictions
        )
        if exact != score["fair_exact"] or exact != score_map[run_dir.name]:
            raise RuntimeError(f"{run_dir.name}: score mismatch")

    documentation = (
        ROOT / "README.md",
        ROOT / "README.zh-CN.md",
        ROOT / "README.ja.md",
        ROOT / "methodology" / "METHODOLOGY.md",
        ROOT / "results" / "LEADERBOARD.md",
    )
    for readme in documentation[:3]:
        text = readme.read_text(encoding="utf-8")
        if "⚠️" not in text or "400" not in text or "24" not in text:
            raise RuntimeError(f"{readme.name}: leaderboard/provenance disclosure missing")
        for rank in range(1, 25):
            if f"| {rank} |" not in text:
                raise RuntimeError(f"{readme.name}: leaderboard rank {rank} missing")
        displayed_scores = {
            int(rank): int(exact)
            for rank, exact in re.findall(r"^\| (\d+) \|.*?\*\*(\d+)/400 ", text, flags=re.MULTILINE)
        }
        expected_scores = {row["rank"]: row["exact_400"] for row in board["models"]}
        if displayed_scores != expected_scores:
            raise RuntimeError(f"{readme.name}: displayed leaderboard scores differ from leaderboard.json")

    markdown_link = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
    for document in documentation:
        for target in markdown_link.findall(document.read_text(encoding="utf-8")):
            if target.startswith(("http://", "https://", "#")):
                continue
            target_path = target.split("#", 1)[0]
            if not (document.parent / target_path).resolve().exists():
                raise RuntimeError(f"{document.relative_to(ROOT)}: broken local link {target}")

    prompt_ids = set(re.findall(r'"id":"(AFH-\d{3})"', (ROOT / "prompts" / "one_shot_prompt.txt").read_text(encoding="utf-8")))
    if prompt_ids != set(expected_ids):
        raise RuntimeError("one-shot prompt does not contain all 400 item IDs")

    for path in ROOT.rglob("*.json"):
        if ".git" not in path.parts:
            json.loads(path.read_text(encoding="utf-8"))
    for path in ROOT.rglob("*.jsonl"):
        if ".git" not in path.parts:
            read_jsonl(path)

    secret_pattern = re.compile(r"(?:hf_|gho_)[A-Za-z0-9]{15,}|[A-Z]:\\")
    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        if secret_pattern.search(text):
            raise RuntimeError(f"local path or credential-like string found in {path.relative_to(ROOT)}")

    print(
        json.dumps(
            {
                "ok": True,
                "release": board["release"],
                "questions": len(questions),
                "systems": len(board["models"]),
                "official_entries": sum(row["official"] for row in board["models"]),
                "unofficial_entries": sum(not row["official"] for row in board["models"]),
                **expected_hashes,
            },
            ensure_ascii=False,
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
