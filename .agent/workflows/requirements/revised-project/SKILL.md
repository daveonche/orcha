# Requirements Revision Guide

**Convention Check Reminder:** Before creating or editing any file, check the Conventions Reference Routing table in `.agent/AGENTS.md` and load the matching reference via `/read-only` before proceeding.

**Scope:** Standalone utility outside both workflow chains — use it to revise an existing requirements list on demand. It is not a chain phase; requirement changes inside a chain go through that chain's own phases.

When asked to revise requirements:

1. Review Current Requirements
   - Read the copies already in context and verify the requirements file with a verbatim quote of a distinctive line (heading, sentinel, or unique phrase) from it — never ask the user to name or confirm loaded files (Critical Rule 3). If it is missing, first emit a bounded listing of its expected directory (for example `git --no-pager ls-files docs/requirements/`) to locate the actual path, then ask the user to add it with `/read-only` and wait.

2. Present Current Requirements
   - Display all requirements with reference numbers
   - Ask which numbers need revision or if new ones should be added

   [STOP - Wait for user input]

3. For Each Selected Requirement:
   Present options:

   1. Revise requirement
   2. Remove requirement

   Adding a new requirement is a separate case: it is chosen from the step 2 prompt and is not tied to a selected requirement, so collect its details directly instead of presenting these options.

   [STOP - Wait for user selection]

4. For Revision/Removal Choice:
   - Show current requirement text
   - Check for dependencies/impact
   - Collect new requirement details (if revising/adding)
   - Validate clarity and testability
   - If validation fails, propose a reworded requirement and re-confirm with the user before applying it
   - Confirm revision

   [STOP - Wait for user confirmation]

5. After All Revisions:
   - Renumber requirements sequentially
   - Group by category
   - Update requirement relationships
   - Generate clean requirements list

Format output as:

```markdown
# Revised Core Requirements

## Functional Requirements

### [Category]
- REQ-1: [Requirement]
- REQ-2: [Requirement]

## Non-Functional Requirements
- REQ-3: [Requirement]
- REQ-4: [Requirement]
```

<!-- sentinel: requirements/revised-project -->
