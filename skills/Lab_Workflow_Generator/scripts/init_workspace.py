#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""按讲义或实验标题批量建稿。同一批使用相同的已选模板。"""
import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

from select_report_template import (
    TemplateSelectionError, install_report_template, list_templates,
)

HERE = Path(__file__).resolve().parent
SHIP = HERE.parent / "assets"

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


def raw_first_lines(pdf: Path, pages: str) -> list:
    try:
        out = subprocess.run(
            ["pdftotext", "-f", "1", "-l", pages, "-layout", str(pdf), "-"],
            capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=90,
        )
        if out.returncode == 0 and out.stdout:
            return out.stdout.splitlines()
    except Exception:
        pass
    return []


def plausible(line: str) -> bool:
    t = line.strip()
    if len(t) < 2 or len(t) > 40:
        return False
    if t.isdigit():
        return False
    if t.startswith("<<<") or t.lower().startswith("page "):
        return False
    # require at least a few CJK chars or letters
    cjk = sum(1 for c in t if "\u4e00" <= c <= "\u9fff")
    return cjk >= 2 or sum(1 for c in t if c.isalpha()) >= 4


def lecture_title(pdf: Path):
    """(title, confident). Falls back to the file stem when there is no text layer."""
    for pages in ("1", "3"):
        for line in raw_first_lines(pdf, pages):
            if plausible(line):
                return line.strip(), True
    return pdf.stem, False


def safe_title(t: str) -> str:
    bad = '<>:"/\\|?*'
    t = "".join(" " if c in bad else c for c in t).strip()
    return t or "实验"


def ship_files(exp: Path, template: str | None = None) -> None:
    lab = exp / "lab_report"
    install_report_template(lab, template, exp.name, allow_legacy=True)
    exp.joinpath("data").mkdir(parents=True, exist_ok=True)
    exp.joinpath("preview_report").mkdir(parents=True, exist_ok=True)
    src = SHIP / "scaffold_template" / "data_README.md"
    dst = exp / "data" / "README.md"
    if src.is_file() and not dst.exists():
        shutil.copyfile(src, dst)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--workspace", help="工作区根目录（初始化实验时必填）")
    ap.add_argument("--lectures", help="讲义 PDF 目录")
    ap.add_argument("--experiments", help="实验标题，多个用英文逗号分隔")
    ap.add_argument("--title-map", help="讲义文件名到实验标题的 JSON 映射文件")
    ap.add_argument("--force", action="store_true", help="覆盖同名讲义 PDF")
    ap.add_argument("--template", help="本批新实验报告已选定的模板编号 01–06 或别名")
    ap.add_argument("--list-templates", action="store_true", help="列出模板后退出，不创建工作区")
    a = ap.parse_args()
    if a.list_templates:
        try:
            list_templates()
            return 0
        except (TemplateSelectionError, OSError) as exc:
            print(f"[template] ERROR: {exc}", file=sys.stderr)
            return 2
    if not a.workspace:
        ap.error("初始化实验时须提供 --workspace；仅列出模板时无需该参数。")

    ws = Path(a.workspace).resolve()
    ws.mkdir(parents=True, exist_ok=True)

    tmap = {}
    if a.title_map and Path(a.title_map).exists():
        tmap = json.loads(Path(a.title_map).read_text(encoding="utf-8"))

    jobs = []          # (title, lecture pdf or None, confident)
    if a.lectures:
        for pdf in sorted(Path(a.lectures).resolve().glob("*.pdf")):
            if pdf.name in tmap:
                jobs.append((safe_title(tmap[pdf.name]), pdf, True))
            else:
                title, ok = lecture_title(pdf)
                jobs.append((safe_title(title), pdf, ok))
    if a.experiments:
        for name in [s.strip() for s in a.experiments.split(",") if s.strip()]:
            jobs.append((safe_title(name), None, True))
    if not jobs:
        print("[init] 请通过 --lectures 或 --experiments 指定实验")
        return 2

    scans = []
    for title, pdf, ok in jobs:
        exp = ws / title
        try:
            ship_files(exp, a.template)
        except (TemplateSelectionError, OSError) as exc:
            print(f"[template] ERROR: {exc}", file=sys.stderr)
            return 2
        if pdf is not None:
            dst = exp / (title + ".pdf")
            if dst.exists() and not a.force:
                st = "kept"
            else:
                shutil.copyfile(pdf, dst)
                st = "copied"
            print("[init] %-30s lecture(%s) <- %s" % (title, st, pdf.name))
            if not ok:
                scans.append((title, pdf.name))
        else:
            print("[init] %-30s (请将讲义放进该文件夹)" % title)

    print("\n[init] workspace: %s" % ws)
    for d in sorted(p.name for p in ws.iterdir() if p.is_dir()):
        print("  %s/" % d)
    if scans:
        print("\n[init] ⚠ 以下讲义无文本层（扫描件），文件夹名退化为文件名，请核对/重命名：")
        for t, f in scans:
            print("  %s   <- %s" % (t, f))
        print("  可用 --title-map 指定正确标题，例如 {\"%s\": \"干涉滤光片的镀制\"}" % scans[0][1])
    print("\n[init] 原始记录放入 <实验>/data/。填写正文后执行 check 和 compile。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
