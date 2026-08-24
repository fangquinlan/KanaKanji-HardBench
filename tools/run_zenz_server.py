#!/usr/bin/env python3
"""Run a Zenz GGUF model through a llama.cpp-compatible completion server.

The server must already be running with the target model.  This runner keeps
prompt construction explicit because Zenz v3/v3.2 use a different order from
the legacy ``zenz_evaluate`` helper in AzooKeyKanaKanjiConverter.
"""

from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
INPUT_TAG = "\uEE00"
OUTPUT_TAG = "\uEE01"
CONTEXT_TAG = "\uEE02"
RIGHT_CONTEXT_TAG = "\uEE07"


def read_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]


def build_prompt(item: dict, prompt_format: str) -> str:
    reading = item["input"]
    left = item.get("context_text", "")
    right = item.get("suffix_text", "")

    if prompt_format == "legacy-evaluate":
        # Mirrors ZenzEvaluateCommand.swift: input, optional left context, output.
        prompt = INPUT_TAG + reading
        if left:
            prompt += CONTEXT_TAG + left[-40:]
        return prompt + OUTPUT_TAG

    if prompt_format not in {"v3-left", "v3-bidirectional"}:
        raise ValueError(f"unsupported prompt format: {prompt_format}")

    prompt = ""
    if left:
        prompt += CONTEXT_TAG + left[-40:]
    if prompt_format == "v3-bidirectional" and right:
        prompt += RIGHT_CONTEXT_TAG + right[:40]
    return prompt + INPUT_TAG + reading + OUTPUT_TAG


def complete(server_url: str, prompt: str, n_predict: int, timeout: float) -> str:
    body = json.dumps(
        {
            "prompt": prompt,
            "n_predict": n_predict,
            "temperature": 0,
            "repeat_penalty": 1,
            "cache_prompt": False,
        },
        ensure_ascii=False,
    ).encode("utf-8")
    request = urllib.request.Request(
        server_url.rstrip("/") + "/completion",
        data=body,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        payload = json.load(response)
    content = payload.get("content")
    if not isinstance(content, str):
        raise RuntimeError(f"completion response has no string content: {payload!r}")
    return content


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--questions", type=Path, default=ROOT / "data" / "questions.jsonl")
    parser.add_argument("--server-url", default="http://127.0.0.1:18081")
    parser.add_argument(
        "--prompt-format",
        choices=("legacy-evaluate", "v3-left", "v3-bidirectional"),
        default="v3-bidirectional",
    )
    parser.add_argument("--n-predict", type=int, default=64)
    parser.add_argument("--timeout", type=float, default=30)
    args = parser.parse_args()

    items = read_jsonl(args.questions)
    if not items:
        raise ValueError("questions file is empty")

    predictions: list[dict[str, str]] = []
    for index, item in enumerate(items, start=1):
        prompt = build_prompt(item, args.prompt_format)
        try:
            prediction = complete(args.server_url, prompt, args.n_predict, args.timeout)
        except (OSError, urllib.error.HTTPError, ValueError, RuntimeError) as error:
            raise RuntimeError(f"{item.get('id', index)}: inference failed") from error
        predictions.append({"id": item["id"], "prediction": prediction})
        if index % 25 == 0 or index == len(items):
            print(f"{index}/{len(items)}", file=sys.stderr, flush=True)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        "".join(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n" for row in predictions),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
