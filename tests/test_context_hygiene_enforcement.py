"""Tests enforcing immediate Context Hygiene drops in .agent/AGENTS.md."""

from pathlib import Path

AGENTS_MD = Path(".agent/AGENTS.md")


def _section(text: str, heading_prefix: str) -> str:
    lines = text.splitlines()
    start = next(
        i for i, line in enumerate(lines) if line.strip().startswith(heading_prefix)
    )
    end = next(
        (i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")),
        len(lines),
    )
    return "\n".join(lines[start:end])


def test_context_window_management_drops_immediately_when_done():
    section = _section(AGENTS_MD.read_text(encoding="utf-8"), "## Context Window Management")
    for phrase in (
        "Drop immediately when done",
        "editing or creating files",
        "before verification or commit commands",
        "task wrap up",
    ):
        assert phrase in section, f"Missing expected enforcement phrase: {phrase}"


def test_context_hygiene_covers_all_files_and_emits_drop_immediately():
    section = _section(AGENTS_MD.read_text(encoding="utf-8"), "## Context Hygiene")
    assert "(hard rule)" in section
    for phrase in (
        "newly created files",
        "finished workflow files",
        "same reply that finishes editing or creating",
        "Before emitting test, verification, or commit commands",
        "Never wait for a separate confirmation turn",
    ):
        assert phrase in section, f"Missing expected Context Hygiene rule: {phrase}"


def test_context_hygiene_lists_standing_keeper_exceptions():
    section = _section(AGENTS_MD.read_text(encoding="utf-8"), "## Context Hygiene")
    assert "Standing keepers" in section
    for phrase in (
        "`.agent/AGENTS.md` while this orchestrator role is active",
        "repository root `AGENTS.md` while steps are being verified or committed",
        "`docs/workflow_state.md` while the current task still has steps left",
        "After the final commit at task wrap up it becomes droppable",
    ):
        assert phrase in section, f"Missing expected keeper exception: {phrase}"
