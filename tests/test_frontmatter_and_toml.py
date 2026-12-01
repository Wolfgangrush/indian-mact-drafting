"""Tests for agent/skill YAML frontmatter and Gemini CLI TOML commands."""

import re
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _parse_frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    assert match is not None, f"Missing YAML frontmatter in {path}"
    fields: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            key, val = line.split(":", 1)
            fields[key.strip()] = val.strip()
    return fields


def test_agent_frontmatter_and_restricted_bash():
    agent_files = sorted((ROOT / "agents").glob("*/*.md"))
    assert len(agent_files) == 6
    for agent_file in agent_files:
        fm = _parse_frontmatter(agent_file)
        assert fm.get("name") == agent_file.parent.name
        assert fm.get("description")
        allowed = fm.get("allowed-tools", "")
        assert allowed
        # Unrestricted "Bash" (without command scope) must not be granted to agents processing case docs
        tokens = [t.strip() for t in allowed.split(",")]
        assert "Bash" not in tokens, f"Unrestricted Bash found in {agent_file}"


def test_skill_frontmatter():
    skill_files = sorted((ROOT / "skills").glob("*/SKILL.md"))
    assert len(skill_files) == 12
    for skill_file in skill_files:
        fm = _parse_frontmatter(skill_file)
        assert fm.get("name") == skill_file.parent.name
        assert fm.get("description")
        assert fm.get("allowed-tools")


def _commands_dir() -> Path:
    for candidate in (ROOT / ".gemini" / "commands", ROOT / "dot-gemini" / "commands"):
        if candidate.is_dir():
            return candidate
    raise AssertionError("Neither .gemini/commands nor .gemini/commands directory exists")


def test_gemini_command_tomls_parse_and_are_current():
    cmd_dir = _commands_dir()
    toml_files = sorted(cmd_dir.glob("*.toml"))
    assert len(toml_files) == 7
    for toml_file in toml_files:
        data = tomllib.loads(toml_file.read_text(encoding="utf-8"))
        assert isinstance(data.get("description"), str) and data["description"].strip()
        prompt = data.get("prompt")
        assert isinstance(prompt, str) and prompt.strip()
        assert "Section 163A" not in prompt, f"Obsolete Section 163A in {toml_file.name}"
        assert "criminal complaint" not in prompt, f"Wrong criminal complaint scope in {toml_file.name}"
        assert "CLAUDE_PLUGIN_ROOT" in prompt


def test_pipeline_toml_orchestration_and_inputs():
    pipeline_text = (_commands_dir() / "pipeline.toml").read_text(encoding="utf-8")
    data = tomllib.loads(pipeline_text)
    prompt = data["prompt"]
    assert "invoking the matching slash command" not in prompt
    assert "agents/reader/reader.md" in prompt
    assert "agents/overseer/overseer.md" in prompt
    assert "draft-v1.md" in prompt
    assert "final-draft.md" in prompt
