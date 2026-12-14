#!/usr/bin/env python3
"""Automated public hygiene, link, PNG metadata, JSON, and Skill ZIP verifier."""

from __future__ import annotations

import json
import re
import struct
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@([A-Za-z0-9.-]+\.[A-Za-z]{2,})\b")
ALLOWED_EMAIL_DOMAINS = {"example.com", "example.org", "example.net"}

GENERIC_LEAK_PATTERNS = [
    (r"file:///(?:Users|home|usr)/", "Local workstation file URI"),
    (r"AIza[0-9A-Za-z_-]{35}", "Possible API key"),
    (r"ghp_[A-Za-z0-9]{36}", "Possible GitHub personal access token"),
    (r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----", "Private key header"),
]

SKILL_ZIPS = [
    "starter_pack/workshop-seed-data.zip",
    "starter_pack/backup_skills/exec-meeting-prep.zip",
    "starter_pack/backup_skills/variance-action-check.zip",
    "starter_pack/migration_samples/claude_custom_skill_sample.zip",
]

PNG_FORBIDDEN_CHUNKS = {b"tEXt", b"iTXt", b"zTXt", b"eXIf"}
KEBAB_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def scan_text_content(label: str, text: str, errors: list[str]) -> None:
    for m in EMAIL_RE.finditer(text):
        domain = m.group(1).lower()
        if domain not in ALLOWED_EMAIL_DOMAINS:
            errors.append(f"[EMAIL] {label}: non-example email domain ({m.group(0)!r})")
    for pat, desc in GENERIC_LEAK_PATTERNS:
        for m in re.finditer(pat, text):
            errors.append(f"[HYGIENE] {label}: matched {desc} ({m.group(0)!r})")


def check_text_files(errors: list[str]) -> int:
    checked = 0
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(ROOT).as_posix()
        if rel.startswith(".git/"):
            continue
        if path.suffix.lower() not in {".md", ".sql", ".csv", ".json", ".yaml", ".yml", ".html", ".py", ".txt"}:
            continue
        checked += 1
        text = path.read_text(encoding="utf-8", errors="replace")
        scan_text_content(rel, text, errors)
        if path.suffix.lower() == ".json":
            try:
                json.loads(text)
            except json.JSONDecodeError as exc:
                errors.append(f"[JSON] {rel}: invalid JSON ({exc})")
    return checked


def check_markdown_links(errors: list[str]) -> int:
    links_checked = 0
    link_re = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
    for path in sorted(ROOT.rglob("*.md")):
        rel = path.relative_to(ROOT).as_posix()
        text = path.read_text(encoding="utf-8")
        cleaned = re.sub(r"```[\s\S]*?```", "", text)
        for m in link_re.finditer(cleaned):
            raw = m.group(1).strip().split()[0]
            if raw.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target = raw.split("#")[0]
            if not target:
                continue
            links_checked += 1
            resolved = (path.parent / target).resolve()
            if not resolved.exists():
                errors.append(f"[LINK] {rel}: broken local link -> {raw}")
    return links_checked


def check_png_metadata(errors: list[str]) -> int:
    count = 0
    for path in sorted((ROOT / "images").glob("*.png")):
        count += 1
        data = path.read_bytes()
        if data[:8] != b"\x89PNG\r\n\x1a\n":
            errors.append(f"[PNG] {path.name}: invalid PNG signature")
            continue
        pos = 8
        while pos + 8 <= len(data):
            length, ctype = struct.unpack(">I4s", data[pos : pos + 8])
            if ctype in PNG_FORBIDDEN_CHUNKS:
                errors.append(f"[PNG] {path.name}: contains metadata chunk {ctype.decode('ascii')}")
            pos += 12 + length
            if ctype == b"IEND":
                break
    return count


def validate_skill_md(label: str, content: str, errors: list[str]) -> None:
    if not content.startswith("---\n"):
        errors.append(f"[SKILL] {label}: missing YAML frontmatter")
        return
    end = content.find("\n---", 4)
    if end == -1:
        errors.append(f"[SKILL] {label}: unterminated YAML frontmatter")
        return
    fm = content[4:end]
    name_m = re.search(r"^name:\s*(.+)$", fm, flags=re.MULTILINE)
    desc_m = re.search(r"^description:\s*(.+)$", fm, flags=re.MULTILINE)
    if not name_m:
        errors.append(f"[SKILL] {label}: missing name field")
    else:
        name = name_m.group(1).strip().strip("\"'")
        if len(name) > 64 or not KEBAB_RE.match(name):
            errors.append(f"[SKILL] {label}: invalid kebab-case name {name!r}")
    if not desc_m:
        errors.append(f"[SKILL] {label}: missing description field")
    else:
        desc = desc_m.group(1).strip().strip("\"'")
        if not desc or len(desc) > 1024:
            errors.append(f"[SKILL] {label}: invalid description length ({len(desc)})")


def check_zips(errors: list[str]) -> int:
    checked = 0
    for path in sorted(ROOT.rglob("*.zip")):
        rel = path.relative_to(ROOT).as_posix()
        checked += 1
        with zipfile.ZipFile(path, "r") as zf:
            bad = zf.testzip()
            if bad is not None:
                errors.append(f"[ZIP] {rel}: corrupt entry {bad}")
                continue
            names = [n for n in zf.namelist() if not n.endswith("/")]
            for n in names:
                if "__MACOSX" in n or n.endswith(".DS_Store") or n.startswith("/") or ".." in n.split("/"):
                    errors.append(f"[ZIP] {rel}: disallowed entry {n!r}")
                if n.endswith((".md", ".py", ".json", ".yaml", ".yml")):
                    txt = zf.read(n).decode("utf-8", errors="replace")
                    scan_text_content(f"{rel}:{n}", txt, errors)
            if rel in SKILL_ZIPS:
                if "SKILL.md" not in names:
                    errors.append(f"[ZIP-SKILL] {rel}: SKILL.md must sit at archive root (found {names})")
                else:
                    validate_skill_md(f"{rel}:SKILL.md", zf.read("SKILL.md").decode("utf-8"), errors)
    return checked


def main() -> int:
    errors: list[str] = []
    n_text = check_text_files(errors)
    n_links = check_markdown_links(errors)
    n_pngs = check_png_metadata(errors)
    n_zips = check_zips(errors)
    if errors:
        print("VERIFICATION FAILED:")
        for err in errors:
            print("  -", err)
        return 1
    print(f"VERIFICATION PASSED: {n_text} text files, {n_links} local links, {n_pngs} PNGs, {n_zips} ZIPs clean.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
