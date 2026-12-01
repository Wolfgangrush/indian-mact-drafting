"""Tests for .docx build, table-fixing, and md-to-docx pairing scripts."""

import ast
import importlib.util
import shutil
import subprocess
import sys
from pathlib import Path
from unittest.mock import patch

from docx import Document
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parent.parent
BASE_DIR = ROOT / "skills" / "_mact_drafting_base"


def _load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_build_reference_docx_clean_and_mact_focused(tmp_path: Path):
    script = BASE_DIR / "build_reference_docx.py"
    source = script.read_text(encoding="utf-8")

    # Verify no unused import or variable flagged in F-22
    assert "WD_ALIGN_VERTICAL" not in source
    tree = ast.parse(source)
    assigned = {
        node.id
        for node in ast.walk(tree)
        if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store)
    }
    assert "p" not in assigned

    # Verify High Court copy-paste leftovers were replaced with MACT content
    for leftover in ("WRIT PETITION UNDER ARTICLE 226", "SECOND APPEAL", "SUBSTANTIAL QUESTIONS OF LAW"):
        assert leftover not in source

    mod = _load_module("build_reference_docx", script)
    out_docx = tmp_path / "reference.docx"
    with patch.object(mod, "OUT_PATH", out_docx):
        mod.main()

    assert out_docx.exists()
    doc = Document(str(out_docx))
    normal = doc.styles["Normal"]
    assert normal.font.name == "Times New Roman"
    assert normal.font.size.pt == 14
    header_xml = doc.sections[0].header.paragraphs[0]._p.xml
    assert "PAGE" in header_xml


def test_fix_docx_tables_applies_fixed_layout_and_header_styling(tmp_path: Path):
    script = BASE_DIR / "fix_docx_tables.py"
    mod = _load_module("fix_docx_tables", script)

    sample = tmp_path / "sample.docx"
    doc = Document()
    for cols in (2, 3, 4, 5):
        tbl = doc.add_table(rows=2, cols=cols)
        for c in range(cols):
            tbl.cell(0, c).text = f"Col{c + 1}"
            tbl.cell(1, c).text = f"Val{c + 1}"
    doc.save(str(sample))

    with patch.object(sys, "argv", [str(script), str(sample)]):
        mod.main()

    fixed = Document(str(sample))
    assert len(fixed.tables) == 4
    for tbl, expected_cols in zip(fixed.tables, (2, 3, 4, 5)):
        layouts = tbl._tbl.tblPr.findall(qn("w:tblLayout"))
        assert len(layouts) == 1
        assert layouts[0].get(qn("w:type")) == "fixed"

        grid_cols = tbl._tbl.find(qn("w:tblGrid")).findall(qn("w:gridCol"))
        assert len(grid_cols) == expected_cols

        for cell in tbl.rows[0].cells:
            for para in cell.paragraphs:
                for run in para.runs:
                    assert run.bold is True


def test_pair_md_to_docx_preflight_and_errors(tmp_path: Path):
    sh_script = BASE_DIR / "pair_md_to_docx.sh"
    bash = shutil.which("bash")
    assert bash is not None

    syntax = subprocess.run([bash, "-n", str(sh_script)], capture_output=True, text=True)
    assert syntax.returncode == 0, syntax.stderr

    no_args = subprocess.run([bash, str(sh_script)], capture_output=True, text=True)
    assert no_args.returncode == 1
    assert "Usage:" in no_args.stderr

    missing_md = subprocess.run([bash, str(sh_script), str(tmp_path / "missing.md")], capture_output=True, text=True)
    assert missing_md.returncode == 2
    assert "ERROR:" in missing_md.stderr

    # Simulate missing pandoc in PATH while keeping dirname available
    dummy_md = tmp_path / "dummy.md"
    dummy_md.write_text("# Test\n\nBody.\n", encoding="utf-8")
    bin_dir = tmp_path / "empty_bin"
    bin_dir.mkdir()
    dirname_bin = shutil.which("dirname")
    if dirname_bin:
        (bin_dir / "dirname").symlink_to(dirname_bin)

    no_pandoc = subprocess.run(
        [bash, str(sh_script), str(dummy_md)],
        capture_output=True,
        text=True,
        env={"PATH": str(bin_dir)},
    )
    assert no_pandoc.returncode == 3
    assert "pandoc is not installed" in no_pandoc.stderr
