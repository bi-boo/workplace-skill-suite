#!/usr/bin/env python3
from __future__ import annotations

import re
import shutil
from pathlib import Path

import fitz
from PIL import Image


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "提交材料" / "超出预期-职场三件套-赛事提交-文本版.md"
OUT = ROOT / "提交材料" / "超出预期-职场三件套-赛事提交-文本版.pdf"
CANONICAL_OUT = ROOT / "提交材料" / "超出预期-职场三件套-赛事提交.pdf"

PAGE_W, PAGE_H = fitz.paper_size("a4")
MARGIN_L, MARGIN_R = 54, 54
MARGIN_T, MARGIN_B = 52, 56
CONTENT_W = PAGE_W - MARGIN_L - MARGIN_R
FONT_FILE = "/System/Library/Fonts/Hiragino Sans GB.ttc"
FONT = "HiraginoSansGB"
TEXT_FONT = fitz.Font(fontfile=FONT_FILE)
INK = (0.12, 0.11, 0.10)
MUTED = (0.42, 0.38, 0.34)
LIGHT = (0.93, 0.91, 0.88)
ACCENT = (0.92, 0.32, 0.12)


def text_width(text: str, size: float) -> float:
    return TEXT_FONT.text_length(text, fontsize=size)


def wrap_text(text: str, width: float, size: float) -> list[str]:
    text = text.strip()
    if not text:
        return [""]
    lines: list[str] = []
    current = ""
    last_break = -1
    for ch in text:
        current += ch
        if ch in " ，。；：、/)-]，）】":
            last_break = len(current)
        if text_width(current, size) > width:
            if last_break > 0 and last_break < len(current):
                lines.append(current[:last_break].strip())
                current = current[last_break:].strip()
            else:
                lines.append(current[:-1].strip())
                current = ch
            last_break = -1
    if current.strip():
        lines.append(current.strip())
    return lines


class PdfBuilder:
    def __init__(self) -> None:
        self.doc = fitz.open()
        self.page = None
        self.y = MARGIN_T
        self.page_no = 0
        self.new_page()

    def new_page(self) -> None:
        self.page = self.doc.new_page(width=PAGE_W, height=PAGE_H)
        self.page_no += 1
        self.y = MARGIN_T
        self.page.draw_line(
            (MARGIN_L, PAGE_H - 38),
            (PAGE_W - MARGIN_R, PAGE_H - 38),
            color=LIGHT,
            width=0.5,
        )
        self.page.insert_text(
            (MARGIN_L, PAGE_H - 24),
            "超出预期 · 职场三件套",
            fontsize=8,
            fontname=FONT,
            fontfile=FONT_FILE,
            color=MUTED,
        )
        self.page.insert_text(
            (PAGE_W - MARGIN_R - 34, PAGE_H - 24),
            str(self.page_no),
            fontsize=8,
            fontname=FONT,
            fontfile=FONT_FILE,
            color=MUTED,
        )

    def ensure(self, height: float) -> None:
        if self.y + height > PAGE_H - MARGIN_B:
            self.new_page()

    def para(self, text: str, size: float = 10.5, color=INK, indent: float = 0, gap: float = 8) -> None:
        lines = wrap_text(text, CONTENT_W - indent, size)
        leading = size * 1.55
        self.ensure(len(lines) * leading + gap)
        for line in lines:
            self.page.insert_text((MARGIN_L + indent, self.y), line, fontsize=size, fontname=FONT, fontfile=FONT_FILE, color=color)
            self.y += leading
        self.y += gap

    def heading(self, text: str, level: int) -> None:
        if level == 1:
            lines = wrap_text(text, CONTENT_W, 23)
            self.ensure(46 + len(lines) * 30)
            for line in lines:
                self.page.insert_text((MARGIN_L, self.y), line, fontsize=23, fontname=FONT, fontfile=FONT_FILE, color=INK)
                self.y += 30
            self.page.draw_line((MARGIN_L, self.y), (MARGIN_L + 120, self.y), color=ACCENT, width=2)
            self.y += 18
        elif level == 2:
            lines = wrap_text(text, CONTENT_W, 15.5)
            self.ensure(20 + len(lines) * 22)
            self.y += 4
            for line in lines:
                self.page.insert_text((MARGIN_L, self.y), line, fontsize=15.5, fontname=FONT, fontfile=FONT_FILE, color=INK)
                self.y += 22
            self.y += 2
        else:
            lines = wrap_text(text, CONTENT_W, 12.5)
            self.ensure(16 + len(lines) * 19)
            for line in lines:
                self.page.insert_text((MARGIN_L, self.y), line, fontsize=12.5, fontname=FONT, fontfile=FONT_FILE, color=ACCENT)
                self.y += 19
            self.y += 1

    def bullet(self, text: str) -> None:
        lines = wrap_text(text, CONTENT_W - 18, 10.2)
        leading = 15.5
        self.ensure(len(lines) * leading + 5)
        self.page.insert_text((MARGIN_L, self.y), "•", fontsize=10.2, fontname=FONT, fontfile=FONT_FILE, color=ACCENT)
        for i, line in enumerate(lines):
            self.page.insert_text((MARGIN_L + 16, self.y), line, fontsize=10.2, fontname=FONT, fontfile=FONT_FILE, color=INK)
            self.y += leading
        self.y += 5

    def table(self, rows: list[list[str]]) -> None:
        if not rows:
            return
        cols = max(len(r) for r in rows)
        rows = [r + [""] * (cols - len(r)) for r in rows]
        widths = [CONTENT_W / cols] * cols
        size = 8.3 if cols >= 4 else 9.0
        leading = size * 1.45
        pad_x, pad_y = 5, 6
        for idx, row in enumerate(rows):
            wrapped = [wrap_text(cell, widths[i] - pad_x * 2, size) for i, cell in enumerate(row)]
            row_h = max(len(cell_lines) for cell_lines in wrapped) * leading + pad_y * 2
            self.ensure(row_h + 2)
            x = MARGIN_L
            fill = (0.96, 0.94, 0.91) if idx == 0 else None
            for i, cell_lines in enumerate(wrapped):
                rect = fitz.Rect(x, self.y, x + widths[i], self.y + row_h)
                self.page.draw_rect(rect, color=LIGHT, fill=fill, width=0.45)
                yy = self.y + pad_y + size
                for line in cell_lines:
                    self.page.insert_text((x + pad_x, yy), line, fontsize=size, fontname=FONT, fontfile=FONT_FILE, color=INK if idx else (0.18, 0.16, 0.14))
                    yy += leading
                x += widths[i]
            self.y += row_h
        self.y += 10

    def image(self, alt: str, rel_path: str) -> None:
        path = (SRC.parent / rel_path).resolve()
        if not path.exists():
            self.para(f"[截图缺失] {rel_path}", color=ACCENT)
            return
        with Image.open(path) as im:
            iw, ih = im.size
        max_h = 360
        scale = min(CONTENT_W / iw, max_h / ih)
        w, h = iw * scale, ih * scale
        self.ensure(h + 34)
        x = MARGIN_L + (CONTENT_W - w) / 2
        rect = fitz.Rect(x, self.y, x + w, self.y + h)
        self.page.insert_image(rect, filename=str(path))
        self.y += h + 7
        self.page.insert_text((MARGIN_L, self.y), alt, fontsize=8.5, fontname=FONT, fontfile=FONT_FILE, color=MUTED)
        self.y += 18

    def save(self) -> None:
        self.doc.set_metadata(
            {
                "title": "超出预期：把上级隐性标准变成可复用 AI 工作流",
                "author": "职场三件套项目组",
                "subject": "赛事提交材料",
            }
        )
        self.doc.save(OUT, garbage=4, deflate=True)
        shutil.copyfile(OUT, CANONICAL_OUT)
        self.doc.close()


def parse_table(lines: list[str], start: int) -> tuple[list[list[str]], int]:
    rows: list[list[str]] = []
    i = start
    while i < len(lines) and lines[i].strip().startswith("|"):
        parts = [p.strip() for p in lines[i].strip().strip("|").split("|")]
        if not all(re.fullmatch(r":?-{2,}:?", p or "") for p in parts):
            rows.append(parts)
        i += 1
    return rows, i


def render() -> None:
    lines = SRC.read_text(encoding="utf-8").splitlines()
    pdf = PdfBuilder()
    i = 0
    para_buf: list[str] = []

    def flush_para() -> None:
        nonlocal para_buf
        if para_buf:
            pdf.para(" ".join(para_buf))
            para_buf = []

    while i < len(lines):
        line = lines[i].rstrip()
        stripped = line.strip()
        if not stripped:
            flush_para()
            i += 1
            continue
        if stripped == "<!-- pagebreak -->":
            flush_para()
            pdf.new_page()
            i += 1
            continue
        img = re.fullmatch(r"!\[(.*?)\]\((.*?)\)", stripped)
        if img:
            flush_para()
            pdf.image(img.group(1), img.group(2))
            i += 1
            continue
        if stripped.startswith("|"):
            flush_para()
            rows, i = parse_table(lines, i)
            pdf.table(rows)
            continue
        if stripped.startswith("#"):
            flush_para()
            level = len(stripped) - len(stripped.lstrip("#"))
            pdf.heading(stripped[level:].strip(), min(level, 3))
            i += 1
            continue
        if stripped.startswith("- "):
            flush_para()
            pdf.bullet(stripped[2:].strip())
            i += 1
            continue
        para_buf.append(stripped)
        i += 1
    flush_para()
    pdf.save()


if __name__ == "__main__":
    render()
