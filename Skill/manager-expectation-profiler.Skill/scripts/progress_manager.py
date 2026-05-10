#!/usr/bin/env python3
"""Manage batch progress for the 理解预期 skill.

The script keeps the human-readable Markdown progress file promised by
SKILL.md, while using fcntl.flock and os.replace for safe concurrent updates.
"""

from __future__ import annotations

import argparse
import datetime as dt
import fcntl
import os
import re
import sys
import tempfile
from pathlib import Path


PROGRESS_NAME = "六维提取进度.md"
LOCK_NAME = ".六维提取进度.lock"


def today() -> str:
    return dt.date.today().isoformat()


def progress_path(output: Path) -> Path:
    return output / PROGRESS_NAME


def lock_path(output: Path) -> Path:
    return output / LOCK_NAME


def list_markdown_files(source: Path, output: Path) -> list[str]:
    progress = progress_path(output).resolve()
    files = []
    for path in source.glob("*.md"):
        if path.resolve() == progress:
            continue
        files.append(path.name)
    return sorted(files)


def extract_section(text: str, heading: str) -> str:
    pattern = rf"^## {re.escape(heading)}\n(?P<body>.*?)(?=^## |\Z)"
    match = re.search(pattern, text, re.M | re.S)
    return match.group("body") if match else ""


def parse_config(text: str) -> dict[str, str]:
    body = extract_section(text, "配置")
    config = {}
    for line in body.splitlines():
        match = re.match(r"- ([^:：]+)[:：](.*)$", line.strip())
        if match:
            config[match.group(1).strip()] = match.group(2).strip()
    return config


def parse_table(text: str, heading: str) -> list[list[str]]:
    body = extract_section(text, heading)
    rows = []
    for line in body.splitlines():
        line = line.strip()
        if not line.startswith("|") or set(line.replace("|", "").strip()) <= {"-"}:
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if cells and cells[0] not in {"文件名", "<files>"}:
            rows.append(cells)
    return rows


def render_progress(
    source: str,
    batch_size: int,
    latest_batch: int,
    processed: list[list[str]],
    processing: list[list[str]],
    pending: list[str],
) -> str:
    processed_rows = "\n".join(
        f"| {name} | {batch} | {date} |" for name, batch, date in processed
    )
    processing_rows = "\n".join(
        f"| {name} | {batch} | {claimed_at} |" for name, batch, claimed_at in processing
    )
    pending_rows = "\n".join(f"| {name} |" for name in pending)

    return f"""# 六维提取进度

## 配置
- 源目录:{source}
- 批次大小:{batch_size}
- 最近批次:{latest_batch:02d}

## 已处理文件
| 文件名 | 批次 | 处理日期 |
|--------|------|---------|
{processed_rows}

## 处理中文件
| 文件名 | 批次 | 认领时间 |
|--------|------|---------|
{processing_rows}

## 待处理文件
| 文件名 |
|--------|
{pending_rows}
"""


def atomic_write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=f".{path.name}.", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as tmp:
            tmp.write(content)
            tmp.flush()
            os.fsync(tmp.fileno())
        os.replace(tmp_name, path)
    finally:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)


class LockedProgress:
    def __init__(self, output: Path):
        self.output = output
        self.lock_file = None

    def __enter__(self) -> "LockedProgress":
        self.output.mkdir(parents=True, exist_ok=True)
        self.lock_file = open(lock_path(self.output), "w", encoding="utf-8")
        fcntl.flock(self.lock_file.fileno(), fcntl.LOCK_EX)
        return self

    def __exit__(self, exc_type, exc, tb) -> None:
        if self.lock_file:
            fcntl.flock(self.lock_file.fileno(), fcntl.LOCK_UN)
            self.lock_file.close()


def read_state(output: Path) -> tuple[dict[str, str], list[list[str]], list[list[str]], list[str]]:
    path = progress_path(output)
    if not path.exists():
        raise SystemExit(f"进度文件不存在: {path}")
    text = path.read_text(encoding="utf-8")
    config = parse_config(text)
    processed = parse_table(text, "已处理文件")
    processing = parse_table(text, "处理中文件")
    pending = [row[0] for row in parse_table(text, "待处理文件")]
    return config, processed, processing, pending


def cmd_init(args: argparse.Namespace) -> None:
    source = args.source.resolve()
    output = args.output.resolve()
    files = list_markdown_files(source, output)
    with LockedProgress(output):
        content = render_progress(
            source=str(source),
            batch_size=args.batch_size,
            latest_batch=0,
            processed=[],
            processing=[],
            pending=files,
        )
        atomic_write(progress_path(output), content)
    print(f"初始化完成: {progress_path(output)}")
    print(f"待处理文件: {len(files)}")


def cmd_claim(args: argparse.Namespace) -> None:
    output = args.output.resolve()
    with LockedProgress(output):
        config, processed, processing, pending = read_state(output)
        if not pending:
            print("没有待处理文件")
            return
        batch_size = int(config.get("批次大小", args.batch_size or 5))
        latest = int(config.get("最近批次", "0"))
        batch_no = latest + 1
        claimed = pending[:batch_size]
        rest = pending[batch_size:]
        now = dt.datetime.now().isoformat(timespec="seconds")
        processing.extend([[name, f"{batch_no:02d}", now] for name in claimed])
        content = render_progress(
            source=config.get("源目录", ""),
            batch_size=batch_size,
            latest_batch=batch_no,
            processed=processed,
            processing=processing,
            pending=rest,
        )
        atomic_write(progress_path(output), content)
    print(f"批次 {batch_no:02d} 已认领:")
    for name in claimed:
        print(f"- {name}")


def cmd_complete(args: argparse.Namespace) -> None:
    output = args.output.resolve()
    batch = f"{int(args.batch):02d}"
    with LockedProgress(output):
        config, processed, processing, pending = read_state(output)
        done = []
        still_processing = []
        requested = set(args.files or [])
        for row in processing:
            name, row_batch, _claimed_at = row
            if row_batch == batch and (not requested or name in requested):
                done.append([name, row_batch, today()])
            else:
                still_processing.append(row)
        if not done:
            raise SystemExit(f"没有找到可完成的批次文件: {batch}")
        processed.extend(done)
        content = render_progress(
            source=config.get("源目录", ""),
            batch_size=int(config.get("批次大小", "5")),
            latest_batch=int(config.get("最近批次", "0")),
            processed=processed,
            processing=still_processing,
            pending=pending,
        )
        atomic_write(progress_path(output), content)
    print(f"批次 {batch} 已完成:")
    for name, _batch, _date in done:
        print(f"- {name}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="理解预期批量画像进度管理")
    sub = parser.add_subparsers(dest="command", required=True)

    init = sub.add_parser("init", help="扫描源目录并初始化进度文件")
    init.add_argument("--source", required=True, type=Path, help="会议转写稿目录")
    init.add_argument("--output", required=True, type=Path, help="输出目录")
    init.add_argument("--batch-size", default=5, type=int, help="每批认领文件数")
    init.set_defaults(func=cmd_init)

    claim = sub.add_parser("claim", help="认领下一批待处理文件")
    claim.add_argument("--output", required=True, type=Path, help="输出目录")
    claim.add_argument("--batch-size", type=int, help="进度文件缺少配置时的兜底批次大小")
    claim.set_defaults(func=cmd_claim)

    complete = sub.add_parser("complete", help="把处理中文件移入已处理")
    complete.add_argument("--output", required=True, type=Path, help="输出目录")
    complete.add_argument("--batch", required=True, help="批次号，如 01")
    complete.add_argument("--files", nargs="*", help="只完成批次中的指定文件；不传则完成整个批次")
    complete.set_defaults(func=cmd_complete)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    args.func(args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
