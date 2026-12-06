# Orcha (Orchestration Agent) Context

Agent context for this repository: Orcha, an agent workflow and context
orchestrator. Aider runs in docker here, and the `.agent/`
folder is installed into consumer projects for orchestration.

## Build and test commands

- Run tests: `mkdir -p .log && bash -o pipefail -c "python3 -m pytest --exitfirst 2>&1 | tail -n 50" > .log/pytest.log 2>&1 && { echo OK; tail -n 1 .log/pytest.log; } || { echo FAILED; tail -n 20 .log/pytest.log; }`

Each element of the command is mandatory:

- `mkdir -p .log &&` — creates the gitignored log directory first so the
  redirect cannot fail on a missing directory.
- `bash -o pipefail -c` — the login shell may be dash; this wrapper guarantees
  bash, and pipefail preserves the test suite's exit code through the tail so
  the OK conditional sees the real result.
- `--exitfirst` — pytest's own stop-early option (`python3 -m pytest --help`:
  "Exit instantly on first error or failed test"); halts at the first failing
  test instead of dumping every failure of a large suite.
- `2>&1` — merges stderr (dependency-manager noise prints there) into the same
  stream.
- `| tail -n 50` — bounds what the log holds while always retaining the tail,
  where the result block prints (pytest's summary line or the failure summary).
- `> .log/pytest.log 2>&1` — forwards the bounded output into the gitignored
  log so the chat channel never receives the suite's progress lines.
- `&& { echo OK; tail -n 1 .log/pytest.log; }` — OK prints only when every
  test passed; the log's last line is pytest's summary, so it prints as the
  evidence line for records.
- `|| { echo FAILED; tail -n 20 .log/pytest.log; }` — on any failure, prints
  FAILED plus the failure block tail from the log.

## Testing instructions

- Run the test command and fix failures before finishing a change. It prints
  OK plus pytest's summary line when all tests pass, and FAILED plus the
  failure tail when they do not; the full output stays in `.log/pytest.log`.

## Release commands

When the user types `release auto` or `release <version>` in chat, run the
release script in the log-redirect form — it runs the pytest suite twice
(clean-tree preflight and post-bump validation) and would flood the context
bare:

- `release auto`:
  `mkdir -p .log && ./scripts/release.sh --auto > .log/release.log 2>&1 && echo OK || { echo FAILED; grep -nE "error|FAILED|ERROR" .log/release.log | tail -n 20; }`
- `release <version>`:
  `mkdir -p .log && ./scripts/release.sh <version> > .log/release.log 2>&1 && echo OK || { echo FAILED; grep -nE "error|FAILED|ERROR" .log/release.log | tail -n 20; }`

`<version>` is the v-prefixed tag to cut; add the prefix when the user types a
bare number (`release 2.0.3` runs `./scripts/release.sh v2.0.3`), per the
script's own validation. `--auto` instead increments the current pinned
reference's patch segment. The script enforces its prerequisites itself
(branch main, clean tree, in sync with origin/main, tag unused) and dies with
an `error:` line into the log when they fail — report the failure tail, never
retry blindly. OK means the bump was committed, tagged, and pushed to origin.

## Repository-specific workflow rules

These rules apply only to this repository (consumer projects use their own
root `AGENTS.md`):

- **Per-step push policy:** Chain `git --no-pager push origin main` onto each
  step-boundary commit in this repository (`Commit Discipline` in
  `.agent/AGENTS.md`). An `origin/main` decoration on HEAD during the
  pre-commit guard is expected once per-step pushes are active.
- **State pointer test:** `tests/test_workflow_state_pointer.py` mechanically
  enforces the `docs/workflow_state.md` rules in this repository.
- **Authoring `.agent/` packs:** Before editing files inside `.agent/`, load
  the matching authoring reference with `/read-only`:
  - Creating or improving an agent skill (drafting, evals, benchmarking,
    description optimization): `.agent/specs/skill-creator/SKILL.md`
  - Creating or editing anything under `.agent/specs/` (`SKILL.md`,
    `SKILL.meta.md`, `rules/`, pack `references/`):
    `.agent/specs/references/spec-pack-standard.md`
  - Creating or editing anything under `.agent/workflows/` (`SKILL.md`,
    `SKILL.meta.md`, `references/`):
    `.agent/specs/references/workflow-pack-standard.md`
