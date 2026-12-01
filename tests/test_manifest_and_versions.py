"""Tests for plugin manifest, packaging metadata, and version consistency."""

import json
import re
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_plugin_json_schema_and_version_matches_changelog():
    plugin_data = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    for key in ("name", "version", "description"):
        assert key in plugin_data and isinstance(plugin_data[key], str) and plugin_data[key].strip()
    assert isinstance(plugin_data.get("repository"), str)

    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    match = re.search(r"^## \[([^\]]+)\]", changelog, re.MULTILINE)
    assert match is not None, "CHANGELOG.md must contain a version heading"
    assert plugin_data["version"] == match.group(1)


def test_readme_and_stubs_match_plugin_version():
    plugin_version = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))["version"]
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    stubs = (ROOT / "state-config" / "exemplars" / "_STUBS.md").read_text(encoding="utf-8")
    assert f"v{plugin_version}" in readme
    assert f"v{plugin_version}" in stubs


def test_packaging_manifests_declare_python_docx():
    requirements = (ROOT / "requirements.txt").read_text(encoding="utf-8")
    assert "python-docx" in requirements

    pyproject = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    deps = pyproject["project"]["dependencies"]
    assert any(dep.startswith("python-docx") for dep in deps)
