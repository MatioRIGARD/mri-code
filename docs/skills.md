# Skills

Every step of `mri-code` is a **skill**. You launch a step with its slash command
`/mri-code-<name>`; the agent may also pick a skill on its own when its description matches the
task. At the end of a step the agent suggests the next command *and the model tier to run it
with* (per `skills/mri-code-shared/models.md`), so you can switch model before launching.

![Full skill map](diagrams/skills-map.svg)

<sub>Core flow (left), on-demand skills (right), internal sub-skills (bottom).</sub>

## Core flow

The happy path from idea to shipped code. Each step reads the previous step's artifact and
writes the next.

| Command | Does | In → out |
|---|---|---|
| `/mri-code-brainstorm` | Facilitated, challenging brainstorming — the agent draws ideas out of you, pushes on assumptions, then converges. | idea → `brief.md` |
| `/mri-code-forge` | Pressure-tests the idea through a fixed multi-persona panel until it hardens, clarifies, or dies cheaply. | `brief.md` → *hardened* / *killed* |
| `/mri-code-design` | The analysis→execution **bridge**: takes product intent as given and designs the architecture. Runs in plan mode. | `brief.md` → `spec.md` |
| `/mri-code-devplan` | Breaks the spec into an ordered plan of independent, checkable tasks. Runs in plan mode. | `spec.md` → `plan.md` |
| `/mri-code-scaffold-python` | Scaffolds the project structure (uv + ruff + pytest + mypy, `src/` layout) from the template. New projects only. | `plan.md` → project skeleton |
| `/mri-code-implement` | Executes the plan task by task, test-first, dispatching each task to the `code-implementer` agent and its review to `code-reviewer`. | `plan.md` → code + tests |
| `/mri-code-review` | The review method: verifies the work meets the spec and plan before integration. Also applied by the `code-reviewer` agent. | code → review findings |
| `/mri-code-finish` | Completes the work: merge, PR, or cleanup. | reviewed code → integrated |

## On-demand skills

Suggested at the right moment, then you return to the flow.

| Command | Does | When |
|---|---|---|
| `/mri-code-elicit` | Reconsiders and deepens the last output (Socratic, first principles, pre-mortem, red-team…). | any output feels thin |
| `/mri-code-adversarial-review` | Cynical audit of a document (brief, spec, plan, diff) → findings report; looks for what's missing as much as what's wrong. | before trusting a doc |
| `/mri-code-market-research` | Market research (competition, customers, trends) on current web data, with cited sources. | after forge |
| `/mri-code-domain-research` | Domain/industry research: expertise, terminology, patterns, regulatory constraints. | after forge |
| `/mri-code-technical-research` | Technical research: feasibility, architecture options, libraries, integration patterns. | after forge |
| `/mri-code-document-project` | Documents an existing (brownfield) project — structure, stack, conventions, how to run/test — to give the agent context. | ahead of brainstorm, on an existing repo |
| `/mri-code-debug` | Systematic root-cause investigation before proposing fixes. | a bug or failing test |
| `/mri-code-meta-prompt` | Turns a vague request into a precise, ready-to-use prompt. Standalone — outside the pipeline. | anytime |
| `/mri-code-resume` | Re-reads `progress.md` and re-enters the current step. | resuming a session |

## Internal sub-skills

Invoked automatically by the flow (mainly by `implement`) — not user entry points.

| Skill | Does |
|---|---|
| `mri-code-tdd` | Red → green → refactor discipline for every feature or bugfix. |
| `mri-code-verify` | Runs the repository's checks (prek when configured, else its own test and lint commands) and confirms the output before any success claim. |
| `mri-code-worktrees` | Ensures an isolated workspace (native tools, or a git worktree fallback) before implementation. |

## Agents

The skills hand some work to dedicated Claude Code agents, shipped in `agents/`. Without them,
the skills fall back to a general subagent with the same prompt, except
`mri-code-adversarial-review`, which needs `doc-reviewer`.

| Agent | Used by | Does |
|---|---|---|
| `code-implementer` | `mri-code-implement` | Implements one task test-first and returns the evidence. |
| `code-reviewer` | `mri-code-implement` | Reviews a task or the whole branch, read-only. |
| `code-researcher` | the three research skills | Answers one research question with cited sources. |
| `doc-reviewer` | `mri-code-adversarial-review` | Hostile second reading of a document, read-only. |

## Where the work lives

Pipeline documents are written to `docs/` at the project's git root:

- `brief.md`, `spec.md`, `plan.md`: the outputs of brainstorm, design and devplan.
- `progress.md`: the phase tracker `/mri-code-resume` reads to pick the pipeline back up.
- research and context documents: `research-*.md`, `project-context.md`.

Implementation bookkeeping (task briefs, reports, the task ledger) goes to a git-ignored `.sdd/`
directory. State lives on disk, not in the conversation, so a session can end and resume cleanly.
