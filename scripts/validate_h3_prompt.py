#!/usr/bin/env python3
"""Deterministic preflight checks for consumer-facing MiniMax H3 prompts."""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path


SECTION_NAMES = ["参考素材说明", "核心创意", "画面过程描述"]
VAGUE_PHRASES = [
    "英雄构图",
    "镜头编舞",
    "接棒",
    "持续存在",
    "进入新的构图",
    "高级感",
    "电影感",
    "炫酷特效",
    "丰富运镜",
    "视觉冲击力",
]
HISTORY_LEAKS = [
    "上一版",
    "上一次",
    "之前的提示词",
    "之前生成",
    "不要再犯",
    "和之前不同",
    "修改为",
]
CONTRADICTION_PAIRS = [
    ("缓慢", "短促"),
    ("缓慢", "迅速"),
    ("静止", "继续移动"),
    ("完全不动", "转身"),
]
TIME_RANGE_RE = re.compile(
    r"(?P<start>\d+(?::\d{1,2}(?:\.\d+)?)?|\d+(?:\.\d+)?)\s*[—–-]\s*"
    r"(?P<end>\d+(?::\d{1,2}(?:\.\d+)?)?|\d+(?:\.\d+)?)\s*秒"
)
PICTURE_RE = re.compile(r"@图片\s*(\d+)")


@dataclass
class Issue:
    level: str
    code: str
    message: str
    line: int | None = None


def parse_time(value: str) -> float:
    if ":" not in value:
        return float(value)
    minutes, seconds = value.split(":", 1)
    return float(minutes) * 60 + float(seconds)


def line_number(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def section_span(text: str, name: str) -> tuple[int, int] | None:
    match = re.search(rf"【{re.escape(name)}】", text)
    if not match:
        return None
    next_match = re.search(r"\n【[^】]+】", text[match.end() :])
    end = len(text) if not next_match else match.end() + next_match.start()
    return match.end(), end


def validate(
    text: str,
    expected_duration: float | None = None,
    exact_title: str | None = None,
    canonical_subject: str | None = None,
    aliases: list[str] | None = None,
) -> list[Issue]:
    issues: list[Issue] = []

    positions: list[int] = []
    for name in SECTION_NAMES:
        match = re.search(rf"【{re.escape(name)}】", text)
        if not match:
            issues.append(Issue("ERROR", "missing-section", f"缺少【{name}】。"))
        else:
            positions.append(match.start())
    if len(positions) == len(SECTION_NAMES) and positions != sorted(positions):
        issues.append(Issue("ERROR", "section-order", "三个官方提示词部分的顺序不正确。"))

    ranges: list[tuple[float, float, int]] = []
    for match in TIME_RANGE_RE.finditer(text):
        start = parse_time(match.group("start"))
        end = parse_time(match.group("end"))
        line = line_number(text, match.start())
        ranges.append((start, end, line))
        if end <= start:
            issues.append(Issue("ERROR", "invalid-time-range", f"时间段{start:g}—{end:g}秒无效。", line))

    if not ranges:
        issues.append(Issue("WARN", "no-timeline", "未识别到“起始—结束秒”的时间段。"))
    else:
        if abs(ranges[0][0]) > 0.011:
            issues.append(Issue("WARN", "timeline-start", f"第一段从{ranges[0][0]:g}秒开始，不是0秒。", ranges[0][2]))
        for previous, current in zip(ranges, ranges[1:]):
            delta = current[0] - previous[1]
            if delta > 0.011:
                issues.append(Issue("ERROR", "timeline-gap", f"{previous[1]:g}—{current[0]:g}秒之间存在空档。", current[2]))
            elif delta < -0.011:
                issues.append(Issue("ERROR", "timeline-overlap", f"从{current[0]:g}秒开始的段落与上一段重叠。", current[2]))
        if expected_duration is not None and abs(ranges[-1][1] - expected_duration) > 0.011:
            issues.append(
                Issue(
                    "ERROR",
                    "duration-mismatch",
                    f"时间轴结束于{ranges[-1][1]:g}秒，目标为{expected_duration:g}秒。",
                    ranges[-1][2],
                )
            )

    reference_span = section_span(text, "参考素材说明")
    declared: set[int] = set()
    if reference_span:
        declared = {int(n) for n in PICTURE_RE.findall(text[reference_span[0] : reference_span[1]])}
    used = {int(n) for n in PICTURE_RE.findall(text)}
    undeclared = sorted(used - declared)
    if undeclared:
        issues.append(Issue("ERROR", "undeclared-reference", f"这些图片被使用但未在参考素材说明中声明：{undeclared}。"))
    if declared:
        expected = set(range(1, max(declared) + 1))
        missing_numbers = sorted(expected - declared)
        if missing_numbers:
            issues.append(Issue("WARN", "reference-number-gap", f"图片编号存在空缺：{missing_numbers}。"))
        process_span = section_span(text, "画面过程描述")
        process_text = text[process_span[0] : process_span[1]] if process_span else ""
        unused_in_process = sorted(n for n in declared if f"@图片{n}" not in process_text)
        if unused_in_process:
            issues.append(Issue("WARN", "reference-not-bound", f"这些已声明图片未在画面过程中明确使用：{unused_in_process}。"))

    for phrase in VAGUE_PHRASES:
        for match in re.finditer(re.escape(phrase), text):
            issues.append(Issue("WARN", "vague-phrase", f"“{phrase}”可能无法产生唯一可见画面。", line_number(text, match.start())))
    for phrase in HISTORY_LEAKS:
        for match in re.finditer(re.escape(phrase), text):
            issues.append(Issue("WARN", "history-leak", f"“{phrase}”可能泄露修改过程，请改写为当前正向要求。", line_number(text, match.start())))

    for index, line_text in enumerate(text.splitlines(), start=1):
        for left, right in CONTRADICTION_PAIRS:
            if left in line_text and right in line_text:
                issues.append(Issue("WARN", "possible-contradiction", f"同一句同时出现“{left}”和“{right}”，请核对动作阶段。", index))
        if len(line_text.strip()) > 420:
            issues.append(Issue("WARN", "dense-line", "单行超过420个字符，可能包含过多同级指令。", index))

    negative_count = len(re.findall(r"(?:不要|禁止|不得|避免|不使用|不出现|不转变)", text))
    if negative_count > 12:
        issues.append(Issue("WARN", "negative-overload", f"检测到{negative_count}个负向约束；请确认它们都来自当前项目。"))

    if exact_title:
        occurrences = text.count(exact_title)
        if occurrences == 0:
            issues.append(Issue("ERROR", "missing-title", f"未找到必须准确显示的标题：{exact_title}"))
        title_ranges = []
        for start, end, line in ranges:
            lines = text.splitlines()
            block_start = line - 1
            next_line = len(lines)
            for _, _, other_line in ranges:
                if other_line > line:
                    next_line = other_line - 1
                    break
            block = "\n".join(lines[block_start:next_line])
            if exact_title in block:
                title_ranges.append((start, end, line))
        if title_ranges and max(end - start for start, end, _ in title_ranges) < 0.8:
            issues.append(Issue("WARN", "short-title-hold", "包含准确标题的最长时间段少于0.8秒。", title_ranges[-1][2]))

    if canonical_subject and aliases:
        present_aliases = sorted({alias for alias in aliases if alias and alias != canonical_subject and alias in text})
        if present_aliases:
            issues.append(
                Issue(
                    "WARN",
                    "subject-alias-mix",
                    f"主体应统一称为“{canonical_subject}”，仍检测到：{present_aliases}。",
                )
            )

    return issues


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="检查MiniMax H3消费端提示词的结构、时间轴和常见歧义。")
    parser.add_argument("prompt", nargs="?", help="提示词文本文件；省略时从stdin读取。")
    parser.add_argument("--duration", type=float, help="目标总时长（秒）。")
    parser.add_argument("--title", help="必须准确出现的标题。")
    parser.add_argument("--canonical-subject", help="统一主体名称，例如“男主”。")
    parser.add_argument("--alias", action="append", default=[], help="不应再出现的主体别名，可重复。")
    parser.add_argument("--json", action="store_true", help="以JSON输出。")
    parser.add_argument("--strict", action="store_true", help="存在警告时也返回非零退出码。")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    if args.prompt:
        text = Path(args.prompt).read_text(encoding="utf-8")
    else:
        text = sys.stdin.read()
    issues = validate(text, args.duration, args.title, args.canonical_subject, args.alias)

    if args.json:
        print(json.dumps([asdict(issue) for issue in issues], ensure_ascii=False, indent=2))
    elif not issues:
        print("PASS：未发现确定性结构问题。")
    else:
        for issue in issues:
            location = f" line {issue.line}" if issue.line else ""
            print(f"{issue.level} [{issue.code}]{location}: {issue.message}")

    has_error = any(issue.level == "ERROR" for issue in issues)
    has_warning = any(issue.level == "WARN" for issue in issues)
    return 1 if has_error or (args.strict and has_warning) else 0


if __name__ == "__main__":
    raise SystemExit(main())
