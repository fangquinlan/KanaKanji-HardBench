#!/usr/bin/env python3
"""Synchronize the three README leaderboard tables and release counters."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

from build_leaderboard import ASTRA_SCORE_NOTE, format_score_marker, format_size_efficiency


ROOT = Path(__file__).resolve().parents[1]


LOCALES = {
    "README.md": {
        "header": "| Rank | Model | Provenance | AFH-400 | Added 100 | Prior 300 | Correct/MiB |\n|---:|---|---|---:|---:|---:|---:|",
        "efficiency_note": "**Correct/MiB** divides the AFH-400 correct count by the published weight file size in MiB (1,048,576 bytes). Higher is better. This excludes the default dictionary for [Nagamochi + azooKey](methodology/METHODOLOGY.md#nagamochi-with-azookey) (30.78 MiB), the [Genmai](methodology/METHODOLOGY.md#genmai-90m-v212-core-ml-int8) dictionary (38.41 MiB), and the bundled dictionaries for [Mitsume](methodology/METHODOLOGY.md#mitsume-v1-protocol) (155.70–155.71 MiB). Mitsume labels describe the published weights.",
        "astra_note": f"{ASTRA_SCORE_NOTE} [Item review](methodology/METHODOLOGY.md#hosted-model-reference).",
        "official_heading": "### Official systems ({official_count})",
        "all_summary": "Show all {count} systems, including unofficial / experimental entries",
        "labels": {
            "official_upstream": "Official upstream",
            "official_product": "Official product",
            "official_service_user_submission": "Official service · user-supplied run",
            "unofficial_derivative": "⚠️ **Unofficial**",
        },
    },
    "README.zh-CN.md": {
        "header": "| 排名 | 模型 | 来源 | AFH-400 | 新增100题 | 原300题 | 正确题数/MiB |\n|---:|---|---|---:|---:|---:|---:|",
        "efficiency_note": "**正确题数/MiB** 为 AFH-400 答对题数除以发布的权重文件体积（1 MiB = 1,048,576 字节），越高越好。计算时不计入 [Nagamochi + azooKey](methodology/METHODOLOGY.md#nagamochi-with-azookey) 的默认词典（30.78 MiB）、[Genmai](methodology/METHODOLOGY.md#genmai-90m-v212-core-ml-int8) 的词典（38.41 MiB）和 [Mitsume](methodology/METHODOLOGY.md#mitsume-v1-protocol) 随附的词典（155.70–155.71 MiB）。Mitsume 标注的是权重发布格式。",
        "astra_note": "‡ Astra 在新增 100 题中拿到满分。复核其余 10 道失分题时，发现 3 题给出了合理的同音答案，2 题既有题面歧义又多写了解释，3 题选中了金标词但把解释一并写入答案，另有 2 题确实转错了词。[逐题复核](methodology/METHODOLOGY.md#hosted-model-reference)",
        "official_heading": "### 官方模型（{official_count}）",
        "all_summary": "展开全部 {count} 个系统（含非官方/实验性模型）",
        "labels": {
            "official_upstream": "上游官方",
            "official_product": "官方产品",
            "official_service_user_submission": "官方服务·用户提交结果",
            "unofficial_derivative": "⚠️ **非官方**",
        },
    },
    "README.ja.md": {
        "header": "| 順位 | モデル | 出所 | AFH-400 | 追加100問 | 従来300問 | 正答数/MiB |\n|---:|---|---|---:|---:|---:|---:|",
        "efficiency_note": "**正答数/MiB** は、AFH-400 の正答数を公開された重みファイルのサイズ（1 MiB = 1,048,576 バイト）で割った値で、高いほど効率的です。[Nagamochi + azooKey](methodology/METHODOLOGY.md#nagamochi-with-azookey) の標準辞書（30.78 MiB）、[Genmai](methodology/METHODOLOGY.md#genmai-90m-v212-core-ml-int8) の辞書（38.41 MiB）、[Mitsume](methodology/METHODOLOGY.md#mitsume-v1-protocol) の同梱辞書（155.70–155.71 MiB）は含めません。Mitsume の表記は配布時の重み形式を示します。",
        "astra_note": "‡ Astra は追加 100 問で満点でした。失点した 10 問を見直すと、文脈に合う別解が 3 問、文脈の曖昧さと説明文の混入が重なったものが 2 問、正解に説明を添えたものが 3 問、変換自体を誤ったものが 2 問でした。[項目別の確認結果](methodology/METHODOLOGY.md#hosted-model-reference)",
        "official_heading": "### 公式システム（{official_count}）",
        "all_summary": "全 {count} システム（非公式・実験版を含む）を表示",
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


def render_table(rows: list[dict], locale: dict, *, rerank: bool = False) -> str:
    lines = [locale["header"]]
    for index, row in enumerate(rows, 1):
        name = row["display_name"]
        if row.get("source_url"):
            name = f"[{name}]({row['source_url']})"
        if row["calibrator"]:
            name += " †"
        provenance = locale["labels"][row["provenance_status"]]
        rank = index if rerank else row["rank"]
        lines.append(
            f"| {rank} | {name} | {provenance} | "
            f"**{row['exact_400']}/400 ({row['accuracy_400']:.2%})**{format_score_marker(row)} | "
            f"{row['round2_exact_100']} | {row['base_exact_300']} | {format_size_efficiency(row)} |"
        )
    return "\n".join(lines)


def render_leaderboard_block(board: dict, locale: dict) -> str:
    official = [row for row in board["models"] if row["official"]]
    official_heading = locale["official_heading"].format(official_count=len(official))
    all_summary = locale["all_summary"].format(count=board["system_count"])
    return "\n".join(
        [
            "<!-- leaderboard:start -->",
            official_heading,
            "",
            render_table(official, locale, rerank=True),
            "",
            locale["astra_note"],
            "",
            locale["efficiency_note"],
            "",
            "<details>",
            f"<summary>{all_summary}</summary>",
            "",
            render_table(board["models"], locale),
            "",
            "</details>",
            "<!-- leaderboard:end -->",
        ]
    )


def main() -> None:
    board = json.loads((ROOT / "results" / "leaderboard.json").read_text(encoding="utf-8"))
    answer_hash = sha256(ROOT / "data" / "answer_key.jsonl")
    count = board["system_count"]
    non_calibrators = count - 3
    for filename, locale in LOCALES.items():
        path = ROOT / filename
        text = path.read_text(encoding="utf-8")
        block = render_leaderboard_block(board, locale)
        marker_pattern = r"(?ms)^<!-- leaderboard:start -->\r?\n.*?^<!-- leaderboard:end -->\r?$"
        if re.search(marker_pattern, text):
            updated, replacements = re.subn(marker_pattern, block, text, count=1)
        else:
            updated, replacements = re.subn(
                r"(?ms)^\| (?:Rank|排名|順位) \|.*?^\| \d+ \|.*?\|\r?\n(?=\r?\n)",
                block + "\n",
                text,
                count=1,
            )
        if replacements != 1:
            raise RuntimeError(f"{filename}: could not locate exactly one leaderboard table")
        updated = re.sub(r"AFH-400 v\d+\.\d+", board["release"], updated)
        # Update only current-inventory statements. Historical audit counts later in
        # each README describe a specific release event and must remain unchanged.
        updated = re.sub(
            r"Complete predictions and per-item score details for \d+ tested systems",
            f"Complete predictions and per-item score details for {count} tested systems",
            updated,
        )
        updated = re.sub(
            r"predictions, scores, and per-item details for all \d+ systems",
            f"predictions, scores, and per-item details for all {count} systems",
            updated,
        )
        updated = re.sub(r"The other \d+ systems", f"The other {non_calibrators} systems", updated)
        updated = re.sub(r"公开 \d+ 个参测系统", f"公开 {count} 个参测系统", updated)
        updated = re.sub(
            r"：\d+ 个系统的预测、总分和逐题明细",
            f"：{count} 个系统的预测、总分和逐题明细",
            updated,
        )
        updated = re.sub(r"其余 \d+ 个系统", f"其余 {non_calibrators} 个系统", updated)
        updated = re.sub(
            r"- \d+ システムの予測全文と項目別採点結果を公開",
            f"- {count} システムの予測全文と項目別採点結果を公開",
            updated,
        )
        updated = re.sub(
            r"：\d+ システムの予測・得点・項目別結果",
            f"：{count} システムの予測・得点・項目別結果",
            updated,
        )
        updated = re.sub(r"他の \d+ システム", f"他の {non_calibrators} システム", updated)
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
