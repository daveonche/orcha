"""Release pin consistency across the whole bump file set.

The release script bumps the pinned reference in every file listed in
its BUMP_FILES array, and its post-bump suite run exercises this test
on every release. The CI release-tag-guard job, by contrast, asserts
only that the tag equals DEFAULT_REF in scripts/install.sh, so a hand
edit of the installer pin leaves README.md pointing at the old release
URL and the fixture suites asserting it while CI stays green. This
test turns the whole bump set into one enforced invariant: every file
the release script bumps must contain the current pinned reference.
Presence is asserted, never absence, so documented example references
(the README --ref v1.0.0 lines and the v1.0.2 to v1.0.3 auto increment
prose) and historical comments (the v1.0.24 blob hash note) stay
valid.
"""

import re
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RELEASE = PROJECT_ROOT / "scripts" / "release.sh"
INSTALLER = PROJECT_ROOT / "scripts" / "install.sh"


def _bump_files() -> list[str]:
    """Return the BUMP_FILES entries parsed from scripts/release.sh."""
    text = RELEASE.read_text()
    block = re.search(r"readonly BUMP_FILES=\(\n(.*?)\n\)", text, re.DOTALL)
    assert block, "could not locate the BUMP_FILES array in scripts/release.sh"
    files = re.findall(r'"([^"]+)"', block.group(1))
    assert files, "BUMP_FILES parsed empty; check the release script layout"
    return files


def _pinned_ref() -> str:
    """Return DEFAULT_REF parsed from scripts/install.sh."""
    match = re.search(
        r'^readonly DEFAULT_REF="(.*)"$', INSTALLER.read_text(), re.MULTILINE
    )
    assert match, "could not locate DEFAULT_REF in scripts/install.sh"
    return match.group(1)


def test_pinned_ref_is_a_version():
    """DEFAULT_REF is a v-prefixed semantic version."""
    ref = _pinned_ref()
    assert re.fullmatch(r"v\d+\.\d+\.\d+", ref), (
        f"DEFAULT_REF {ref!r} is not a v-prefixed version"
    )


def test_every_bump_file_carries_the_pinned_ref():
    """Every file the release script bumps mentions the pinned reference."""
    ref = _pinned_ref()
    for rel in _bump_files():
        if rel == "scripts/install.sh":
            continue  # source of truth; its pin is checked by the version test
        text = (PROJECT_ROOT / rel).read_text()
        assert ref in text, (
            f"{rel} does not mention the pinned reference {ref}; bump the "
            "whole set together with scripts/release.sh"
        )
