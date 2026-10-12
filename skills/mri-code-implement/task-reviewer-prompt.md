# Task Reviewer Prompt Template

Use this template when dispatching the review of one task's change.

**With agents (Claude Code):** dispatch the `code-reviewer` agent and send the Task block only —
the agent carries the role, the read-only authority, and the `mri-code-review` method.

**Without agents:** prepend the Fallback block to the Task block and dispatch a general-purpose
subagent.

## Task block

```
  description: "Review Task N (task-scoped)"
  model: [MODEL — REQUIRED: choose per SKILL.md Model Selection; an omitted
         model silently inherits the session's most expensive one]
  prompt: |
    Review Task N of [PROJECT]. Scope: this task's change only — the
    whole-branch review happens separately after all tasks are complete.

    - Requirements — task brief: [BRIEF_FILE]
      (it already carries the plan's global constraints)
    - Implementer's report: [REPORT_FILE]
    - Change under review: [DIFF_FILE], covering [BASE_SHA]..[HEAD_SHA]
    - Scratch directory: [SCRATCH_DIR]
    - Extra checks for this task: [TASK_CHECKS — omit the line when there are none]
```

## Fallback block

```
    Apply the `mri-code-review` skill: load it, then follow it as written —
    the inputs to demand, the reading method, the severity grades, and the
    output contract are all there. Your review is read-only: do not modify
    the working tree, the index, HEAD, or branch state.
```

## Placeholders

- `[MODEL]` — REQUIRED: reviewer model per SKILL.md Model Selection.
- `[BRIEF_FILE]` — REQUIRED: the task brief (`scripts/task-brief PLAN N` prints the path; the same
  file the implementer worked from).
- `[REPORT_FILE]` — REQUIRED: the file the implementer wrote its detailed report to.
- `[DIFF_FILE]` — REQUIRED: the review package (`scripts/review-package BASE HEAD` prints the
  unique path it wrote; the package never enters the controller's context).
- `[SCRATCH_DIR]` — REQUIRED: the task's scratch directory,
  `$(scripts/sdd-workspace --scratch)/task-N`, the same as the implementer's.
- `[BASE_SHA]`, `[HEAD_SHA]` — the range the package covers.
- `[TASK_CHECKS]` — concrete, task-specific checks only. Never pre-judge a finding's severity and
  never tell the reviewer what not to flag.

**Reviewer returns:** the `mri-code-review` output — verdict (`APPROVED` / `NEEDS_FIXES` /
`NEEDS_CONTEXT`), requirements, findings by severity, checks run, strengths.

A fix dispatch can address requirement gaps and quality findings together; the re-review covers
both.
