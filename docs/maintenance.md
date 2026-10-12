# Maintenance

The source of these skills is the author's agent toolbox, `mri-agent`, where they are used
daily. This repository is a hand-made copy of them, adapted to run anywhere. It is meant to be
merged back later, so its layout mirrors the toolbox's.

## Mapping

| This repository | mri-agent |
|---|---|
| `skills/mri-code-*/` | `06-ai/skills/mri-code/mri-code-*/` |
| `skills/mri-code-shared/models.md`, `constitution.md`, `templates/` | `06-ai/skills/mri-code/models.md`, `constitution.md`, `templates/` |
| `agents/<name>.md` | `06-ai/agents/<name>.md` (`code-implementer`, `code-reviewer`, `code-researcher`, `doc-reviewer`) |

`mri-android-emulator`, also filed under `06-ai/skills/mri-code/` in the toolbox, is not part
of mri-code and is not copied.

## Adaptations made in the copy

The toolbox copy refers to its own layout. When copying, apply these changes:

1. `06-ai/skills/mri-code/{models.md,constitution.md,templates/}` → `../mri-code-shared/…`,
   relative to the skill directory.
2. `03-projects/<project>/docs/` → `docs/` (the project's git root).
3. Session-specific rules (`01-sessions/`, `02-workspace/`, `MRI_SESSION`, the `dcg` guardrail)
   → the generic case. `scripts/sdd-workspace` is copied unchanged: its session branch only
   applies in a repository with a `01-sessions/` directory.
4. "root `CLAUDE.md` prohibition" → the project's instruction file (`CLAUDE.md` or `AGENTS.md`).
5. `models.md`: the tier-to-model mapping is stated in the file instead of coming from the
   toolbox's `models.toml`.

After a copy, this search must return nothing but the `01-sessions/` line of
`mri-code-implement/SKILL.md` and the header of `scripts/sdd-workspace`:

```bash
grep -rnE '06-ai|01-sessions|02-workspace|03-projects|mri-agent|toolbox|MRI_SESSION|\bdcg\b' skills agents
```

## Toward a single source

Once the toolbox skills use these portable paths themselves, the copy becomes a plain mirror,
and the repository can be published straight from the toolbox (for example with `git subtree`).

## Diagrams

`docs/diagrams/render.sh` regenerates the SVGs from the `.d2` sources (needs `d2`).
