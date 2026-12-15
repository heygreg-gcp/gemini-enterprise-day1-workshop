#!/usr/bin/env python3
"""Automated public hygiene, link, PNG metadata, JSON, PDF, Skill ZIP, and math verifier."""

from __future__ import annotations

import importlib.util
import json
import re
import struct
import sys
import tempfile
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

PROSE_DRIFT_PATTERNS = [
    (r"\b0:45-1:45\b", "Legacy pre-break agenda timestamp"),
    (r"\b2:30-3:00\b", "Legacy pre-break closeout timestamp"),
    (r"\b30-minute keynote\b", "Legacy keynote duration (updated to 25 minutes)"),
    (r"\bright-click\b", "Device-specific verb (use 'open the context menu')"),
    (r"\bdouble-click(?:ing)?\b", "Device-specific verb (avoid 'double-click')"),
    (r"\bone-click\b", "Device-specific phrase (use 'single-step')"),
]

SKILL_ZIPS = [
    "starter_pack/workshop-seed-data.zip",
    "starter_pack/backup_skills/exec-meeting-prep.zip",
    "starter_pack/backup_skills/variance-action-check.zip",
    "starter_pack/migration_samples/claude_custom_skill_sample.zip",
]

ONE_PAGE_PDFS = [
    "starter_pack/attendee_quick_reference.pdf",
    "starter_pack/admin_readiness_checklist.pdf",
    "starter_pack/facilitator_pocket_runbook.pdf",
    "starter_pack/q4_operational_priorities_plan.pdf",
    "starter_pack/customer_escalation_sla_policy.pdf",
    "starter_pack/sample_rfp_cymbal_retail.pdf",
]

PNG_FORBIDDEN_CHUNKS = {b"tEXt", b"iTXt", b"zTXt", b"eXIf"}
KEBAB_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def scan_text_content(label: str, text: str, errors: list[str], check_drift: bool = False) -> None:
    for m in EMAIL_RE.finditer(text):
        domain = m.group(1).lower()
        if domain not in ALLOWED_EMAIL_DOMAINS:
            errors.append(f"[EMAIL] {label}: non-example email domain ({m.group(0)!r})")
    for pat, desc in GENERIC_LEAK_PATTERNS:
        for m in re.finditer(pat, text):
            errors.append(f"[HYGIENE] {label}: matched {desc} ({m.group(0)!r})")
    if check_drift:
        prose = re.sub(r"```[\s\S]*?```", "", text)
        for pat, desc in PROSE_DRIFT_PATTERNS:
            for m in re.finditer(pat, prose, flags=re.IGNORECASE):
                errors.append(f"[DRIFT] {label}: {desc} ({m.group(0)!r})")


def check_text_files(errors: list[str]) -> int:
    checked = 0
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(ROOT).as_posix()
        if rel.startswith(".git/"):
            continue
        if rel.endswith(".metadata.json"):
            errors.append(f"[HYGIENE] {rel}: unexpected editor metadata sidecar file")
            continue
        if path.suffix.lower() not in {".md", ".sql", ".csv", ".json", ".yaml", ".yml", ".html", ".py", ".txt"}:
            continue
        checked += 1
        text = path.read_text(encoding="utf-8", errors="replace")
        scan_text_content(rel, text, errors, check_drift=(path.suffix.lower() == ".md"))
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


def check_one_page_pdfs(errors: list[str]) -> int:
    checked = 0
    for rel in ONE_PAGE_PDFS:
        path = ROOT / rel
        if not path.exists():
            errors.append(f"[PDF] {rel}: missing expected PDF")
            continue
        checked += 1
        data = path.read_bytes()
        if not data.startswith(b"%PDF-"):
            errors.append(f"[PDF] {rel}: invalid PDF header")
            continue
        # Count leaf Page objects (exclude /Type /Pages)
        page_hits = re.findall(rb"/Type\s*/Page(?![A-Za-z])", data)
        if len(page_hits) != 1:
            errors.append(f"[PDF] {rel}: expected 1 page, detected {len(page_hits)}")
    return checked


def check_variance_script_and_datasets(errors: list[str]) -> int:
    """Execute bundled compute_variance.py against both variance_sample.csv and .xlsx."""
    zpath = ROOT / "starter_pack/backup_skills/variance-action-check.zip"
    csv_path = ROOT / "starter_pack/variance_sample.csv"
    xlsx_path = ROOT / "starter_pack/variance_sample.xlsx"
    if not (zpath.exists() and csv_path.exists() and xlsx_path.exists()):
        errors.append("[MATH] Missing variance-action-check.zip or variance_sample files")
        return 0

    with tempfile.TemporaryDirectory() as tmp:
        script_path = Path(tmp) / "compute_variance.py"
        with zipfile.ZipFile(zpath, "r") as zf:
            script_path.write_bytes(zf.read("scripts/compute_variance.py"))
        spec = importlib.util.spec_from_file_location("compute_variance", script_path)
        assert spec and spec.loader
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)

        runs = 0
        for sample in (csv_path, xlsx_path):
            full = mod.analyze(str(sample))
            runs += 1
            if full["flagged_count"] != 3 or full["total_flagged_shortfall_usd"] != "-141000.00":
                errors.append(f"[MATH] {sample.name} full run mismatch: {full}")
            excl = mod.analyze(str(sample), exclude_categories=["MidMarket"])
            runs += 1
            if (
                excl["flagged_count"] != 1
                or excl["total_flagged_shortfall_usd"] != "-68000.00"
                or excl["flagged_rows"][0]["Variance_Pct"] != "-17.89"
            ):
                errors.append(f"[MATH] {sample.name} MidMarket-excluded mismatch: {excl}")
        return runs


def main() -> int:
    errors: list[str] = []
    n_text = check_text_files(errors)
    n_links = check_markdown_links(errors)
    n_pngs = check_png_metadata(errors)
    n_zips = check_zips(errors)
    n_pdfs = check_one_page_pdfs(errors)
    n_math = check_variance_script_and_datasets(errors)
    if errors:
        print("VERIFICATION FAILED:")
        for err in errors:
            print("  -", err)
        return 1
    print(
        f"VERIFICATION PASSED: {n_text} text files, {n_links} local links, "
        f"{n_pngs} PNGs, {n_zips} ZIPs, {n_pdfs} 1-page PDFs, {n_math} exact math runs clean."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
