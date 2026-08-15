#!/usr/bin/env python3
"""Synchronize the three README leaderboard tables and release counters."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


LOCALES = {
    "README.md": {
        "header": "| Rank | Model | Provenance | AFH-400 | Added 100 | Prior 300 |\n|---:|---|---|---:|---:|---:|",
        "labels": {
            "official_upstream": "Official upstream",
            "official_product": "Official product",
            "official_service_user_submission": "Official service · user-supplied run",
            "unofficial_derivative": "⚠️ **Unofficial**",
        },
    },
    "README.zh-CN.md": {
        "header": "| 排名 | 模型 | 来源 | AFH-400 | 新增100题 | 原300题 |\n|---:|---|---|---:|---:|---:|",
        "labels": {
            "official_upstream": "上游官方",
            "official_product": "官方产品",
            "official_service_user_submission": "官方服务·用户提交结果",
            "unofficial_derivative": "⚠️ **非官方**",
        },
    },
    "README.ja.md": {
        "header": "| 順位 | モデル | 出所 | AFH-400 | 追加100問 | 従来300問 |\n|---:|---|---|---:|---:|---:|",
        "labels": {
            "official_upstream": "公式上流版",
            "official_product": "公式製品",
            "official_service_user_submission": "公式サービス・ユーザー提供結果",
            "unofficial_derivative": "⚠️ **非公式**",
        },
    },
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def render_table(board: dict, locale: dict) -> str:
    lines = [locale["header"]]
    for row in board["models"]:
        name = row["display_name"]
        if row.get("source_url"):
            name = f"[{name}]({row['source_url']})"
        if row["calibrator"]:
            name += " †"
        provenance = locale["labels"][row["provenance_status"]]
        lines.append(
            f"| {row['rank']} | {name} | {provenance} | "
            f"**{row['exact_400']}/400 ({row['accuracy_400']:.1%})** | "
            f"{row['round2_exact_100']} | {row['base_exact_300']} |"
        )
    return "\n".join(lines)


def main() -> None:
    board = json.loads((ROOT / "results" / "leaderboard.json").read_text(encoding="utf-8"))
    answer_hash = sha256(ROOT / "data" / "answer_key.jsonl")
    count = board["system_count"]
    non_calibrators = count - 3
    for filename, locale in LOCALES.items():
        path = ROOT / filename
        text = path.read_text(encoding="utf-8")
        table = render_table(board, locale)
        updated, replacements = re.subn(
            r"(?ms)^\| (?:Rank|排名|順位) \|.*?^\| \d+ \|.*?\|\r?\n(?=\r?\n)",
            table + "\n",
            text,
            count=1,
        )
        if replacements != 1:
            raise RuntimeError(f"{filename}: could not locate exactly one leaderboard table")
        updated = re.sub(r"AFH-400 v\d+\.\d+", board["release"], updated)
        updated = updated.replace("24 tested systems", f"{count} tested systems")
        updated = updated.replace("all 24 systems", f"all {count} systems")
        updated = updated.replace("other 21 systems", f"other {non_calibrators} systems")
        updated = updated.replace("24 个参测系统", f"{count} 个参测系统")
        updated = updated.replace("24 个系统", f"{count} 个系统")
        updated = updated.replace("其余 21 个系统", f"其余 {non_calibrators} 个系统")
        updated = updated.replace("24 システム", f"{count} システム")
        updated = updated.replace("他の 21 システム", f"他の {non_calibrators} システム")
        prefixes = ("- Answer key SHA-256: ", "- 金标 SHA-256：", "- 正解キー SHA-256：")
        updated = "\n".join(
            f"{prefix}`{answer_hash}`"
            if (prefix := next((value for value in prefixes if line.startswith(value)), ""))
            else line
            for line in updated.splitlines()
        ) + "\n"
        path.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    main()
