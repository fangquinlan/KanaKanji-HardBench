#!/usr/bin/env python3
"""Run a local Zenz v3.2 Safetensors release on the AFH left-context prompts."""

import argparse
import json
from pathlib import Path

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

from run_zenz_server import ROOT, build_prompt, read_jsonl


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--questions", type=Path, default=ROOT / "data" / "questions.jsonl")
    parser.add_argument("--threads", type=int, default=4)
    parser.add_argument("--batch-size", type=int, default=32)
    args = parser.parse_args()
    items = read_jsonl(args.questions)
    if not items or any(item["suffix_text"] for item in items):
        parser.error("expected nonempty, left-context-only questions")
    if args.batch_size < 1 or args.threads < 1:
        parser.error("batch size and thread count must be positive")

    torch.set_num_threads(args.threads)
    tokenizer = AutoTokenizer.from_pretrained(
        args.snapshot, local_files_only=True, padding_side="left", clean_up_tokenization_spaces=False
    )
    model = AutoModelForCausalLM.from_pretrained(
        args.snapshot, local_files_only=True, dtype=torch.float32
    ).eval()
    # Both releases specify ID 2 (<s>) in generation_config.json, but emit </s> (ID 3).
    eos = tokenizer.eos_token_id
    print(f"Generation config EOS: {model.generation_config.eos_token_id}; tokenizer EOS: {eos}")
    predictions = []
    with torch.inference_mode():
        for start in range(0, len(items), args.batch_size):
            batch = items[start:start + args.batch_size]
            prompts = [build_prompt(item, "v3-left") for item in batch]
            inputs = tokenizer(prompts, padding=True, add_special_tokens=False, return_tensors="pt")
            output = model.generate(
                **inputs, do_sample=False, max_new_tokens=64,
                eos_token_id=eos, pad_token_id=tokenizer.pad_token_id,
            )
            for item, ids in zip(batch, output[:, inputs.input_ids.shape[1]:].tolist(), strict=True):
                if eos in ids:
                    ids = ids[:ids.index(eos)]
                else:
                    print(f"{item['id']}: reached 64 tokens without EOS", flush=True)
                prediction = tokenizer.decode(ids, skip_special_tokens=False)
                predictions.append({"id": item["id"], "prediction": prediction})
            print(f"{len(predictions)}/{len(items)}", flush=True)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8", newline="\n") as stream:
        for row in predictions:
            stream.write(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    main()
