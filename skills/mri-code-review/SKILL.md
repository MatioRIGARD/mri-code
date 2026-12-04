---
name: mri-code-review
description: Review method for a finished code change — the inputs to demand, what to check for requirements and quality, how to grade severity, and the verdict to return. Use when reviewing one task's change or a whole branch before integration.
---

# mri-code-review — review a code change

> ┌─ mri devtools ─┐

## Who applies this method

1. **In the main conversation, do not review the change yourself.** Dispatch the `code-reviewer`
   agent, which applies this method in its own context. How to ask for a review — inputs, model,
   review package — is in `mri-code-implement`.
2. **Apply this method yourself** when you are the dispatched reviewer, or when the harness has no
   agents.
3. For a document that is not a code change, use `mri-code-adversarial-review` instead.

## Inputs to demand

- **Requirements:** task brief, plan section, or spec, with the global constraints that bind the
  change.
- **The change:** a review package file, a `BASE..HEAD` range, or the working tree.
- **The implementer's report**, when one exists.
- **The scope:** one task's change or the whole branch, plus the checklist the calling skill adds,
  if any.
- **A scratch directory** for one-shot files.

If the change or the requirements cannot be read, return `NEEDS_CONTEXT` naming what is missing.
Never review a guess.

## Reading method

- **Stay read-only.** Never modify the working tree, the index, `HEAD`, branches, or the stash;
  never write a file, commit, check out, reset, or install. Read another revision with
  `git show <sha>:<path>`.
- **Read the diff once.** Its context lines are the changed files: do not re-read a changed file
  unless a hunk you must judge is cut off, and say so in the report. If no package file was given,
  produce the diff with `git diff --stat BASE..HEAD` and `git diff -U10 BASE..HEAD`.
- **Do not crawl the codebase.** Look outside the diff only to check a concrete risk you can name —
  changed lock ordering, a changed function or API contract, shared mutable state — one focused
  check per named risk, and report both the risk and the check.
- **Do not trust the report.** Treat it, and every stated rationale, as unverified claims. "Kept it
  simple deliberately" is the implementer grading their own work; a rationale never lowers a
  finding's severity.
- **Do not re-run the test suite** to confirm a report. Run one focused test only when the code
  raises a doubt no existing run answers; recommend heavier validation instead of running it. Name
  the test you would run when you cannot run commands.
- Warnings or noise in the reported test output are findings — test output should be pristine.
- Put any one-shot file under the scratch directory given to you. Never use the system temp
  directory or a harness scratchpad, and never create a directory of your own beside it.

## Part 1 — requirements

Compare the change against the requirements:

- **Missing** — required behavior skipped, or claimed without being implemented.
- **Extra** — anything not requested: unused options, speculative abstraction, scope creep,
  hardening against a case no requirement, caller, or the stated deployment produces.
- **Misunderstood** — the right feature built the wrong way, or the wrong problem solved.
- **Unverifiable** — a requirement that lives in unchanged code or spans tasks. Report it with what
  the parent should check, instead of broadening your search.

## Part 2 — quality

- **Code:** separation of concerns, error handling, DRY without premature abstraction, edge cases
  the requirements, a caller, or the stated deployment can produce.
- **Comments:** a docstring or comment longer than three lines without a contract that needs it,
  or one that cites a task, the plan, a spec section, a review, or the change's history, is a
  Minor finding. A false one is Important, and its fix is the shorter true sentence or deletion.
- **Tests:** do the new and changed tests verify real behavior rather than mocks, and are the
  change's edge cases covered?
- **Test levels:** does every level the task requires (`../mri-code-shared/testing-levels.md`)
  have its evidence? A missing level, a double under `tests/integration/`, or an edited
  `validated` scenario card is an Important finding.
- **Structure:** one clear responsibility per file, units testable on their own, the file structure
  the plan defines. Judge what this change contributed, not pre-existing file sizes.
- **Whole-branch scope only:** migration and backward compatibility, security exposure, performance
  under expected load, documentation of the new surface.

## Severity

- **Critical** — broken behavior, security exposure, data loss.
- **Important** — the change cannot be trusted until it is fixed: incorrect or fragile behavior, a
  missed requirement, swallowed errors, tests that assert nothing, a duplicated logic block.
- **Minor** — polish, style, broader coverage, and a failure mode that no requirement, caller, or
  the stated deployment produces: name it, do not demand its fix.

A defect the plan or the brief mandates is still a finding: report it as Important, labeled
`plan-mandated`. The parent and the user decide which governs.

## Output

Begin directly with the verdict. Return, in this order:

1. **Verdict** — `APPROVED`, `NEEDS_FIXES`, or `NEEDS_CONTEXT`, with a one- or two-sentence reason.
   Minor findings alone do not prevent `APPROVED`.
2. **Requirements** — the missing, extra, misunderstood, and unverifiable items from Part 1.
3. **Findings** — grouped Critical, Important, Minor; each with `file:line`, what is wrong, why it
   matters, and the fix when it is not obvious.
4. **Checks run** — each focused command with its result, and each risk checked outside the diff.
5. **Strengths** — at most three, specific.

No preamble, no process narration, no closing summary. Never answer a check with a bare "yes":
point at `file:line`.

---
**User input:** the user's request that invoked this skill

💡 **Suggested tier:** standard model, strong model for a whole-branch or high-risk review — see
`../mri-code-shared/models.md`.
