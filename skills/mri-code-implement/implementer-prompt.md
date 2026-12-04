# Implementer Subagent Prompt Template

Use this template when dispatching the implementation of one task.

**With agents (Claude Code):** dispatch the `code-implementer` agent and send the Task block only —
the agent carries the role, the TDD and verification method, and the report contract.

**Without agents:** prepend the Fallback block to the Task block and dispatch a general-purpose
subagent.

## Task block

```
  description: "Implement Task N: [task name]"
  model: [MODEL — REQUIRED: choose per SKILL.md Model Selection; an omitted
         model silently inherits the session's most expensive one]
  prompt: |
    Implement Task N of [PROJECT]: [task name].

    - Requirements — read your task brief first: [BRIEF_FILE]
      It is the single source of the exact values to use verbatim.
    - Where this task fits: [one line of scene-setting]
    - Interfaces and decisions from earlier tasks: [INTERFACES]
    - Ambiguity already resolved: [RESOLUTIONS — omit the line when there is none]
    - Work from: [PROJECT_ROOT]
    - Scratch directory for one-shot files: [SCRATCH_DIR]
    - Write your full report to: [REPORT_FILE]
    - Authority beyond editing files: [AUTHORITY — e.g. "commit your work"; omit when none]
```

## Fallback block

```
    Follow the `mri-code-tdd` skill for every behavior change and the
    `mri-code-verify` skill before reporting; load both. Put every one-shot
    file under the scratch directory — never the system temp directory, never
    a new directory of your own beside it.

    Build what the brief asks, no hardening for a case no requirement or
    caller produces. Keep docstrings and comments to one to three lines —
    the what and any non-obvious why — and never cite a task, the plan, a
    spec section, a review, or the history of the change in the code.

    Write to the report file: what you implemented, what you tested with the
    RED and GREEN evidence per behavior, the files changed, the final
    verification command with its exit code, and your gaps and concerns.
    Then return under 15 lines: status (DONE | DONE_WITH_CONCERNS | BLOCKED |
    NEEDS_CONTEXT), the commits, a one-line test summary, your concerns, and
    the report file path. If BLOCKED or NEEDS_CONTEXT, put the specifics in
    that final message — the controller acts on it directly. Never silently
    produce work you are unsure about.
```

## Placeholders

- `[MODEL]` — REQUIRED: implementer model per SKILL.md Model Selection.
- `[BRIEF_FILE]` — REQUIRED: the task brief (`scripts/task-brief PLAN N` prints the path); it
  already carries the plan's global constraints, so never re-paste them.
- `[INTERFACES]` — interfaces and decisions from earlier tasks that the brief cannot know. Never
  paste accumulated prior-task summaries.
- `[PROJECT_ROOT]` — the directory to work from.
- `[SCRATCH_DIR]` — REQUIRED: `$(scripts/sdd-workspace --scratch)/task-N`.
- `[REPORT_FILE]` — REQUIRED: named after the brief (`…/task-N-brief.md` → `…/task-N-report.md`).
- `[AUTHORITY]` — every step beyond editing files that this task grants.

**Implementer returns:** status, commits, a one-line test summary, concerns, and the report file
path. The detail lives in the report file.
