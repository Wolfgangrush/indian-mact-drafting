"""Cross-file consistency checks for privacy, legal rules, and repo counts."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_no_false_privacy_claims():
    forbidden = (
        "Cloud LLM vendors never see your client's real PII",
        "never touches disk",
        "the underlying AI never holds real values",
        "strictly on the user's machine",
    )
    files_to_check = [
        ROOT / "README.md",
        ROOT / "PRIVACY.md",
        ROOT / "NOTICE.md",
        *sorted((ROOT / "agents").glob("*/*.md")),
        *sorted((ROOT / "skills").glob("*/SKILL.md")),
    ]
    for path in files_to_check:
        text = path.read_text(encoding="utf-8")
        for phrase in forbidden:
            assert phrase not in text, f"False privacy claim {phrase!r} found in {path}"


def test_pranay_sethi_permanent_salaried_percentages_consistent():
    for path in (
        ROOT / "README.md",
        ROOT / "agents" / "drafter" / "drafter.md",
        ROOT / "agents" / "verifier" / "verifier.md",
        ROOT / "skills" / "_drafting_common" / "SKILL.md",
    ):
        text = path.read_text(encoding="utf-8")
        for pct in ("50%", "30%", "15%"):
            assert pct in text, f"Missing Pranay Sethi permanent salaried percentage {pct} in {path}"


def test_sarla_verma_table_present_and_descending():
    common = (ROOT / "skills" / "_drafting_common" / "SKILL.md").read_text(encoding="utf-8")
    for row in ("| 15 to 20 years | 18 |", "| 26 to 30 years | 17 |", "| Above 65 years | 5 |"):
        assert row in common


def test_section_166_3_2019_amendment_limitation_present():
    for path in (
        ROOT / "README.md",
        ROOT / "agents" / "verifier" / "verifier.md",
        ROOT / "agents" / "format" / "format.md",
        ROOT / "skills" / "_drafting_common" / "SKILL.md",
    ):
        text = path.read_text(encoding="utf-8")
        assert "1 April 2022" in text or "1 Apr 2022" in text, f"Missing 2019 Amendment date in {path}"
        assert "6-month" in text or "6 months" in text, f"Missing 6-month Section 166(3) limit in {path}"


def test_overseer_and_verifier_contract_aligned():
    overseer = (ROOT / "agents" / "overseer" / "overseer.md").read_text(encoding="utf-8")
    assert "<case-folder>/draft-v2.md" in overseer
    assert "<case-folder>/final-draft.md" in overseer

    verifier = (ROOT / "agents" / "verifier" / "verifier.md").read_text(encoding="utf-8")
    assert "Output-pairing check" in verifier
    assert "orphan .md" in verifier


def test_sibling_and_stub_counts_match():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "13 Indian-court drafting plugins" in readme
    assert "All twelve siblings" in readme
    table_rows = re.findall(r"^\| `[^`]+`[^|]*\| \[", readme, re.MULTILINE)
    assert len(table_rows) == 13

    stubs = (ROOT / "state-config" / "exemplars" / "_STUBS.md").read_text(encoding="utf-8")
    numbered_stubs = re.findall(r"^\d+\. ", stubs, re.MULTILINE)
    assert len(numbered_stubs) == 28
    assert "remaining 28 States and Union Territories" in readme
    assert "deep-validated" not in stubs


def test_gitignore_covers_all_generated_case_outputs():
    gi = (ROOT / ".gitignore").read_text(encoding="utf-8")
    for pattern in ("final-draft.docx", "final-draft.md", "case-facts.docx", "verification-report.docx"):
        assert pattern in gi
