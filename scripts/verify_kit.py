#!/usr/bin/env python3
"""Automated public hygiene, link, PNG metadata, JSON, PDF, Skill ZIP, and math verifier."""

from __future__ import annotations

import importlib.util
import json
import re
import struct
import sys
import tempfile
import xml.etree.ElementTree as ET
import zipfile
from decimal import Decimal, ROUND_HALF_UP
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
    (r"\bfive-question\s+(?:knowledge check|quiz)\b", "Removed Day 1 workshop quiz reference"),
    (r"\bfour-question\s+(?:Day 2\s+)?(?:knowledge check|migration|scale)\b", "Removed Day 2 workshop quiz reference"),
    (r"\bintake_and_quiz_template\.md\b", "Legacy quiz template filename (use intake_and_pulse_templates.md)"),
    (r"\bForm 3\b|\bForm 4\b", "Legacy quiz form numbering (use Form 1 and Form 2)"),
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


def read_xlsx_rows(path: Path) -> list[dict[str, str]]:
    ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    with zipfile.ZipFile(path, "r") as zf:
        root = ET.fromstring(zf.read("xl/worksheets/sheet1.xml"))
    table: list[list[str]] = []
    for row in root.findall(".//m:sheetData/m:row", ns):
        vals: list[str] = []
        for c in row.findall("m:c", ns):
            t_el = c.find("m:is/m:t", ns)
            v_el = c.find("m:v", ns)
            vals.append((t_el.text if t_el is not None else (v_el.text if v_el is not None else "")) or "")
        table.append(vals)
    headers = table[0]
    return [dict(zip(headers, r)) for r in table[1:]]


def q2(val: Decimal) -> str:
    return f"{val.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP):.2f}"


def check_role_workbooks(errors: list[str]) -> int:
    """Verify all five department Role Swap .xlsx workbooks and exact decimal checkpoints."""
    base = ROOT / "starter_pack/role_workbooks"
    expected_files = [
        "finance_cost_center_variance.xlsx",
        "sales_renewal_risk.xlsx",
        "hr_hiring_velocity.xlsx",
        "legal_vendor_compliance.xlsx",
        "it_ops_sla_incidents.xlsx",
    ]
    checked = 0
    for fn in expected_files:
        p = base / fn
        if not p.exists():
            errors.append(f"[XLSX] Missing role workbook: {p.relative_to(ROOT)}")
            return checked
    # 1. Finance
    fin = read_xlsx_rows(base / "finance_cost_center_variance.xlsx")
    checked += 1
    flagged_fin = []
    for r in fin:
        b, a = Decimal(r["Q4_Budget_USD"]), Decimal(r["Q4_Actual_USD"])
        diff = a - b
        pct = (diff / b) * Decimal("100")
        if pct > Decimal("10"):
            flagged_fin.append((r["Cost_Center"], q2(diff), q2(pct)))
    fin_total = sum(Decimal(d) for _, d, _ in flagged_fin)
    fin_ex = sum(Decimal(d) for cc, d, _ in flagged_fin if cc != "CC-522")
    if (
        len(flagged_fin) != 3
        or q2(fin_total) != "95400.00"
        or q2(fin_ex) != "66150.00"
        or ("CC-104", "38400.00", "16.00") not in flagged_fin
    ):
        errors.append(f"[XLSX-MATH] finance_cost_center_variance.xlsx mismatch: {flagged_fin}, {fin_total}, {fin_ex}")

    # 2. Sales
    sales = read_xlsx_rows(base / "sales_renewal_risk.xlsx")
    checked += 1
    risk_sales = [
        r for r in sales
        if int(r["Renewal_Days"]) <= 30 and (Decimal(r["Usage_Target_Pct"]) - Decimal(r["Usage_Actual_Pct"])) > Decimal("10")
    ]
    sales_total = sum(Decimal(r["Annual_Contract_USD"]) for r in risk_sales)
    sales_ent = sum(Decimal(r["Annual_Contract_USD"]) for r in risk_sales if r["Segment"] == "Enterprise")
    if len(risk_sales) != 3 or q2(sales_total) != "725000.00" or q2(sales_ent) != "420000.00":
        errors.append(f"[XLSX-MATH] sales_renewal_risk.xlsx mismatch: {len(risk_sales)}, {sales_total}, {sales_ent}")

    # 3. HR
    hr = read_xlsx_rows(base / "hr_hiring_velocity.xlsx")
    checked += 1
    total_roles = sum(int(r["Open_Roles"]) for r in hr)
    slip_hr = []
    for r in hr:
        t, a = Decimal(r["Target_Days_To_Fill"]), Decimal(r["Actual_Days_To_Fill"])
        pct = ((a - t) / t) * Decimal("100")
        if pct > Decimal("10"):
            slip_hr.append((r["Department"], int(r["Open_Roles"]), q2(pct)))
    flagged_roles = sum(n for _, n, _ in slip_hr)
    flagged_pct = q2((Decimal(flagged_roles) / Decimal(total_roles)) * Decimal("100"))
    ex_it = sum(n for dept, n, _ in slip_hr if dept != "IT Service Desk")
    if total_roles != 50 or flagged_roles != 37 or flagged_pct != "74.00" or ex_it != 27:
        errors.append(f"[XLSX-MATH] hr_hiring_velocity.xlsx mismatch: {total_roles}, {slip_hr}, {flagged_pct}, {ex_it}")

    # 4. Legal
    legal = read_xlsx_rows(base / "legal_vendor_compliance.xlsx")
    checked += 1
    pool = sum(Decimal(r["Contract_Value_USD"]) for r in legal)
    breach = [r for r in legal if int(r["Liability_Cap_Months"]) < 12 and int(r["Breach_Notice_Hours"]) > 48]
    breach_val = sum(Decimal(r["Contract_Value_USD"]) for r in breach)
    breach_pct = q2((breach_val / pool) * Decimal("100"))
    high_val = [r["Vendor_Name"] for r in breach if Decimal(r["Contract_Value_USD"]) > Decimal("300000")]
    if q2(pool) != "1220000.00" or q2(breach_val) != "675000.00" or breach_pct != "55.33" or high_val != ["Summit Cloud"]:
        errors.append(f"[XLSX-MATH] legal_vendor_compliance.xlsx mismatch: {pool}, {breach_val}, {breach_pct}, {high_val}")

    # 5. IT Ops
    itops = read_xlsx_rows(base / "it_ops_sla_incidents.xlsx")
    checked += 1
    burn = [
        (r["Ticket_ID"], r["Priority"], q2((Decimal(r["Elapsed_Hours"]) / Decimal(r["SLA_Limit_Hours"])) * Decimal("100")))
        for r in itops
    ]
    flagged_it = [x for x in burn if Decimal(x[2]) >= Decimal("75")]
    p12 = [x[0] for x in flagged_it if x[1] in {"Priority 1", "Priority 2"}]
    if len(flagged_it) != 3 or p12 != ["INC-4012", "INC-4019"] or ("INC-4012", "Priority 1", "87.50") not in flagged_it:
        errors.append(f"[XLSX-MATH] it_ops_sla_incidents.xlsx mismatch: {burn}")

    # Check email hygiene across all 5 workbooks
    for fn in expected_files:
        for r in read_xlsx_rows(base / fn):
            scan_text_content(f"starter_pack/role_workbooks/{fn}", " ".join(r.values()), errors)
    return checked


def main() -> int:
    errors: list[str] = []
    n_text = check_text_files(errors)
    n_links = check_markdown_links(errors)
    n_pngs = check_png_metadata(errors)
    n_zips = check_zips(errors)
    n_pdfs = check_one_page_pdfs(errors)
    n_math = check_variance_script_and_datasets(errors)
    n_roles = check_role_workbooks(errors)
    if errors:
        print("VERIFICATION FAILED:")
        for err in errors:
            print("  -", err)
        return 1
    print(
        f"VERIFICATION PASSED: {n_text} text files, {n_links} local links, "
        f"{n_pngs} PNGs, {n_zips} ZIPs, {n_pdfs} 1-page PDFs, {n_math} core math runs, "
        f"{n_roles} role workbooks clean."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
