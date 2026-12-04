# Maintenance

These skills come from the author's own agent toolbox, where they are used daily. This
repository is a **snapshot export** of them: the toolbox stays the single source, and each
release here is one commit produced from it, without the toolbox's history. Do not expect
commits to land here one by one.

## Contributions

Issues and pull requests are welcome. An accepted change is reapplied by hand in the toolbox,
then comes back here with the next export: the pull request itself is closed, not merged.

## Portability rules the sources follow

The skills are written to run anywhere, from the toolbox and from this repository alike:

1. A skill reads shared files by the relative path `../mri-code-shared/`, from its own
   directory; `mri-code-shared/` is installed next to the skills, never as a skill.
2. Pipeline documents live in `docs/` at the project's git root.
3. Rules that belong to one environment (work sessions, scratch folders, command guardrails)
   stay in that environment's instruction file. A skill only says "the scratch directory your
   instructions name". The implementation workspace defaults to a git-ignored `.sdd/`; a
   repository that wants another place provides an executable `.sdd-locate` at its root.
4. Prohibitions are those of the project's instruction file (`CLAUDE.md` or `AGENTS.md`).
5. `models.md` states the tier-to-model mapping itself; your instruction file can override it.

## Diagrams

`docs/diagrams/render.sh` regenerates the SVGs from the `.d2` sources (needs `d2`).
