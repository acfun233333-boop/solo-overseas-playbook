#!/usr/bin/env python3
"""
Repository engineering, parity & compliance validator for solo-overseas-playbook.
Checks:
  1. All relative Markdown links point to existing files (zero dead links).
  2. Strict 1-to-1 filename parity between zh/ and en/.
  3. All Mermaid fenced code blocks are properly balanced.
  4. All CSV templates parse cleanly with consistent column counts.
  5. README badge counts match actual Mermaid diagrams, templates, and prompts.
  6. Zero accidental leakage of secrets, local user paths, or hype guarantees.
"""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

MD_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
SECRET_PATTERNS = [
    (re.compile(r"sk-[A-Za-z0-9]{20,}"), "Possible OpenAI/API secret key"),
    (re.compile(r"ghp_[A-Za-z0-9]{20,}"), "Possible GitHub PAT"),
    (re.compile(r"AKIA[0-9A-Z]{16}"), "Possible AWS Access Key"),
    (re.compile(r"C:\\Users\\[^\\\s]+", re.IGNORECASE), "Local Windows user path leak"),
    (re.compile(r"/Users/[^/\s]+"), "Local macOS user path leak"),
    (re.compile(r"PRIVATE KEY-----"), "Private key block"),
]
PROMISE_PATTERNS = [
    (re.compile(r"保证月入|稳赚不赔|三天上首页|包上首页"), "Prohibited guarantee/hype claim"),
]


def iter_markdown_files() -> list[Path]:
    return sorted(p for p in ROOT.rglob("*.md") if ".git" not in p.parts)


def check_links(md_path: Path, text: str) -> list[str]:
    errors: list[str] = []
    cleaned = re.sub(r"```[\s\S]*?```", "", text)
    for match in MD_LINK_RE.finditer(cleaned):
        raw_target = match.group(1).strip()
        if not raw_target or raw_target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        target_no_anchor = raw_target.split("#", 1)[0]
        if not target_no_anchor:
            continue
        resolved = (md_path.parent / target_no_anchor).resolve()
        if not resolved.exists():
            errors.append(
                f"[DEAD LINK] {md_path.relative_to(ROOT)} -> '{raw_target}' not found"
            )
    return errors


def check_mermaid_blocks(md_path: Path, text: str) -> tuple[int, list[str]]:
    errors: list[str] = []
    lines = text.splitlines()
    in_fence = False
    in_mermaid = False
    mermaid_count = 0
    open_line = 0

    for idx, line in enumerate(lines, start=1):
        stripped = line.strip()
        if stripped.startswith("```"):
            if not in_fence:
                in_fence = True
                if stripped.startswith("```mermaid"):
                    in_mermaid = True
                    mermaid_count += 1
                    open_line = idx
            else:
                in_fence = False
                in_mermaid = False

    if in_fence:
        kind = "Mermaid" if in_mermaid else "Code"
        errors.append(
            f"[UNCLOSED FENCE] {md_path.relative_to(ROOT)}: unclosed {kind} block near line {open_line}"
        )
    return mermaid_count, errors


def check_compliance(md_path: Path, text: str) -> list[str]:
    errors: list[str] = []
    rel = md_path.relative_to(ROOT)
    for pattern, label in SECRET_PATTERNS:
        if pattern.search(text):
            errors.append(f"[LEAK] {rel}: {label}")
    for pattern, label in PROMISE_PATTERNS:
        if pattern.search(text):
            errors.append(f"[HYPE] {rel}: {label}")
    return errors


def check_bilingual_parity() -> list[str]:
    errors: list[str] = []
    zh_dir = ROOT / "zh"
    en_dir = ROOT / "en"
    zh_files = {p.relative_to(zh_dir).as_posix() for p in zh_dir.rglob("*.md")}
    en_files = {p.relative_to(en_dir).as_posix() for p in en_dir.rglob("*.md")}

    for missing in sorted(zh_files - en_files):
        errors.append(f"[PARITY] Missing English mirror: en/{missing}")
    for missing in sorted(en_files - zh_files):
        errors.append(f"[PARITY] Missing Chinese mirror: zh/{missing}")
    return errors


def check_csv_templates() -> tuple[int, list[str]]:
    errors: list[str] = []
    tpl_dir = ROOT / "templates"
    csv_files = sorted(tpl_dir.glob("*.csv"))
    for csv_path in csv_files:
        with csv_path.open("r", encoding="utf-8", newline="") as f:
            rows = list(csv.reader(f))
        if len(rows) < 2:
            errors.append(f"[CSV] {csv_path.relative_to(ROOT)} has fewer than 2 rows")
            continue
        header_len = len(rows[0])
        for row_idx, row in enumerate(rows[1:], start=2):
            if len(row) != header_len:
                errors.append(
                    f"[CSV] {csv_path.relative_to(ROOT)} line {row_idx}: expected {header_len} cols, got {len(row)}"
                )
    md_templates = [p for p in tpl_dir.glob("*.md") if p.name.lower() != "readme.md"]
    return len(csv_files) + len(md_templates), errors


def main() -> int:
    md_files = iter_markdown_files()
    if not md_files:
        print("No Markdown files found.")
        return 1

    all_errors: list[str] = []
    total_mermaid = 0
    zh_mermaid = 0
    en_mermaid = 0
    total_chars = 0

    for md_path in md_files:
        text = md_path.read_text(encoding="utf-8")
        total_chars += len(text)
        all_errors.extend(check_links(md_path, text))
        m_cnt, m_errs = check_mermaid_blocks(md_path, text)
        total_mermaid += m_cnt
        rel_posix = md_path.relative_to(ROOT).as_posix()
        if rel_posix.startswith("zh/") or rel_posix.startswith("skills/"):
            zh_mermaid += m_cnt
        if rel_posix.startswith("en/") or rel_posix.startswith("skills/"):
            en_mermaid += m_cnt
        all_errors.extend(m_errs)
        all_errors.extend(check_compliance(md_path, text))

    all_errors.extend(check_bilingual_parity())
    template_count, csv_errs = check_csv_templates()
    all_errors.extend(csv_errs)

    prompts_text = (ROOT / "PROMPTS.md").read_text(encoding="utf-8")
    prompt_count = len(re.findall(r"^## P\d+\.", prompts_text, flags=re.MULTILINE))

    # Validate badge counts in root, zh, and en READMEs
    root_readme = (ROOT / "README.md").read_text(encoding="utf-8")
    m = re.search(r"Mermaid%20流程图-(\d+)%20张", root_readme)
    if m and int(m.group(1)) != total_mermaid:
        all_errors.append(
            f"[BADGE] README.md claims {m.group(1)} Mermaid diagrams, actual total is {total_mermaid}"
        )
    m = re.search(r"开箱即用模板-(\d+)%20份", root_readme)
    if m and int(m.group(1)) != template_count:
        all_errors.append(
            f"[BADGE] README.md claims {m.group(1)} templates, actual count is {template_count}"
        )
    m = re.search(r"可复制提示词-(\d+)%20条", root_readme)
    if m and int(m.group(1)) != prompt_count:
        all_errors.append(
            f"[BADGE] README.md claims {m.group(1)} prompts, actual count is {prompt_count}"
        )

    zh_readme = (ROOT / "zh" / "README.md").read_text(encoding="utf-8")
    m = re.search(r"Mermaid%20流程图-(\d+)%20张", zh_readme)
    if m and int(m.group(1)) != zh_mermaid:
        all_errors.append(
            f"[BADGE] zh/README.md claims {m.group(1)} Mermaid diagrams, actual zh+skill count is {zh_mermaid}"
        )

    en_readme = (ROOT / "en" / "README.md").read_text(encoding="utf-8")
    m = re.search(r"Mermaid%20Diagrams-(\d+)", en_readme)
    if m and int(m.group(1)) != en_mermaid:
        all_errors.append(
            f"[BADGE] en/README.md claims {m.group(1)} Mermaid diagrams, actual en+skill count is {en_mermaid}"
        )

    print(
        f"Scanned {len(md_files)} Markdown files ({total_chars:,} chars), "
        f"{total_mermaid} total Mermaid diagrams (zh+skill={zh_mermaid}, en+skill={en_mermaid}), "
        f"{template_count} templates, {prompt_count} prompts."
    )
    if all_errors:
        print(f"FAILED with {len(all_errors)} issue(s):")
        for err in all_errors:
            print("  -", err)
        return 1

    print("PASS: zero dead links, strict zh/en parity, valid CSVs, accurate badges, zero leaks.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
