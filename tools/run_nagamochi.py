#!/usr/bin/env python3
"""Evaluate a local Nagamochi BF16 snapshot or a loaded GGUF completion server."""

from __future__ import annotations

import argparse
import json
import sys
import urllib.request
from pathlib import Path

from run_zenz_server import ROOT, build_prompt, read_jsonl


def run_transformers(prompts: list[str], snapshot: Path, limit: int, threads: int):
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer

    torch.set_num_threads(threads)
    tokenizer = AutoTokenizer.from_pretrained(snapshot, local_files_only=True)
    model = AutoModelForCausalLM.from_pretrained(
        snapshot, trust_remote_code=True, local_files_only=True, dtype=torch.bfloat16
    ).eval()
    with torch.inference_mode():
        for prompt in prompts:
            inputs = tokenizer(prompt, return_tensors="pt", add_special_tokens=False)
            output = model.generate(**inputs, max_new_tokens=limit, do_sample=False)
            generated = output[0, inputs.input_ids.shape[1]:].tolist()
            yield tokenizer.decode(generated, skip_special_tokens=True), (
                generated[-1] == model.generation_config.eos_token_id
            )


def run_gguf(prompts: list[str], server_url: str, limit: int):
    def post(route: str, body: dict) -> dict:
        request = urllib.request.Request(
            server_url.rstrip("/") + route,
            data=json.dumps(body).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.load(response)

    for prompt in prompts:
        # Passing the embedded tokenizer's IDs prevents automatic BOS insertion.
        tokens = post("/tokenize", {
            "content": prompt, "add_special": False, "parse_special": True,
        })["tokens"]
        result = post("/completion", {
            "prompt": tokens,
            "n_predict": limit,
            "temperature": 0,
            "samplers": ["temperature"],
            "cache_prompt": False,
        })
        yield result["content"], result["stop_type"] == "eos"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--questions", type=Path, default=ROOT / "data" / "questions.jsonl")
    backend = parser.add_mutually_exclusive_group(required=True)
    backend.add_argument("--snapshot", type=Path)
    backend.add_argument("--server-url")
    parser.add_argument("--max-new-tokens", type=int, default=32)
    parser.add_argument("--threads", type=int, default=4, help="PyTorch CPU threads")
    args = parser.parse_args()

    items = read_jsonl(args.questions)
    if not items or any(item.get("suffix_text") for item in items):
        parser.error("expected nonempty, left-context-only questions")
    prompts = [build_prompt(item, "v3-left") for item in items]
    generated = (
        run_transformers(prompts, args.snapshot, args.max_new_tokens, args.threads)
        if args.snapshot
        else run_gguf(prompts, args.server_url, args.max_new_tokens)
    )

    predictions = []
    for index, (item, (prediction, ended)) in enumerate(zip(items, generated, strict=True), 1):
        if not ended:
            raise RuntimeError(f"{item['id']}: generation did not reach EOS")
        predictions.append({"id": item["id"], "prediction": prediction})
        if index % 25 == 0 or index == len(items):
            print(f"{index}/{len(items)}", file=sys.stderr, flush=True)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8", newline="\n") as output:
        for row in predictions:
            output.write(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    main()
