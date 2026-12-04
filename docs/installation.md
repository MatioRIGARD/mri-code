# Installation

`mri-code` has no installer. The skills are plain folders: make them visible to your agent,
once, at the user level. Symlinks keep them up to date with a simple `git pull`.

## Claude Code, for every project

```bash
git clone https://github.com/MatioRIGARD/mri-code.git ~/mri-code
mkdir -p ~/.claude/skills ~/.claude/agents
ln -s ~/mri-code/skills/* ~/.claude/skills/
ln -s ~/mri-code/agents/*.md ~/.claude/agents/
```

Link **every** entry of `skills/`, including `mri-code-shared/`: the skills read
`models.md`, `constitution.md`, `testing-levels.md` and the project templates from it, by the relative path
`../mri-code-shared/`. Copying instead of linking works too, as long as you copy the same set.

## Claude Code, for one project only

Link the same entries into the project's `.claude/skills/` and `.claude/agents/` instead of
`~/.claude/`. Add those links to the project's `.gitignore` if you do not want to version them.

## Other harnesses

The skills follow the common `SKILL.md` format. Link `skills/*` into the skills directory of your
harness (for example `.agents/skills/` for Codex). The files in `agents/` are Claude Code agent
definitions: other harnesses ignore them, and the skills fall back to a general subagent, except
`mri-code-adversarial-review`, which needs the `doc-reviewer` agent.

## Configuration

- **Constitution**: `skills/mri-code-shared/constitution.md` holds the stack and quality rules the
  skills apply. Edit it to match your preferences.
- **Model tiers**: `skills/mri-code-shared/models.md` suggests a tier (weak, standard, strong)
  per step; your instruction file can map the tiers to other models.
- **Document language**: set it in your project's `AGENTS.md` or `CLAUDE.md`; otherwise the
  documents follow your language.

## Update and removal

- Update: `git -C ~/mri-code pull`.
- Remove: delete the symlinks you created (`find ~/.claude/skills ~/.claude/agents -lname '*mri-code*'`
  lists them), then the clone. Pipeline documents in your projects' `docs/` are yours and stay.
