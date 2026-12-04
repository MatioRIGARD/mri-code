```
 ███╗   ███╗██████╗ ██╗        ██████╗ ██████╗ ██████╗ ███████╗
 ████╗ ████║██╔══██╗██║       ██╔════╝██╔═══██╗██╔══██╗██╔════╝
 ██╔████╔██║██████╔╝██║ █████ ██║     ██║   ██║██║  ██║█████╗  
 ██║╚██╔╝██║██╔══██╗██║ ╚═══╝ ██║     ██║   ██║██║  ██║██╔══╝  
 ██║ ╚═╝ ██║██║  ██║██║       ╚██████╗╚██████╔╝██████╔╝███████╗
 ╚═╝     ╚═╝╚═╝  ╚═╝╚═╝        ╚═════╝ ╚═════╝ ╚═════╝ ╚══════╝
                        idea → shipped
```

# mri-code

**Turn an idea into a shipped Python project, one skill at a time.**

`mri-code` is a set of standalone agent skills that walk a coding agent along the whole path,
from a fuzzy idea to reviewed, tested code. Install them once in your agent's environment: they
are then available in every project, with no file to add to the project itself. You launch each
step and keep control; the agent brings the method.

<p align="center">
  <img src="docs/diagrams/pipeline.svg" alt="mri-code pipeline: brainstorm → forge → design → devplan → scaffold → implement → review → finish" width="340">
</p>

<p align="center"><sub>The core flow. <a href="docs/skills.md">See every skill</a>.</sub></p>

## Quickstart (Claude Code)

```bash
git clone https://github.com/MatioRIGARD/mri-code.git ~/mri-code
mkdir -p ~/.claude/skills ~/.claude/agents
ln -s ~/mri-code/skills/* ~/.claude/skills/
ln -s ~/mri-code/agents/*.md ~/.claude/agents/
```

Open Claude Code in any project and start with **`/mri-code-brainstorm`**: each step suggests
the next one. Resume anytime with **`/mri-code-resume`**. Update with `git -C ~/mri-code pull`.

> Other harnesses, per-project install, update and removal → **[docs/installation.md](docs/installation.md)**.

## What you get

- **A step-by-step pipeline**: `brainstorm → forge → design → devplan → scaffold → implement → review → finish`, plus research, critique, and debug skills on demand.
- **Work that survives the session**: brief, spec, plan and progress are written to the project's `docs/`, so you can stop and `/mri-code-resume` later.
- **Quality built in**: test-first for every task, a verification step before any "done", and independent reviews by dedicated agents.
- **Nothing written into your project** but the pipeline's own documents and the code you ask for.

## Repository layout

```
skills/
  mri-code-*/          one folder per skill (SKILL.md + its files)
  mri-code-shared/     files several skills read: models.md, constitution.md, templates/
agents/                Claude Code agents the skills dispatch work to
docs/                  skill catalogue, installation, maintenance
```

## Documentation

- **[Skills](docs/skills.md)**: the full skill map and what each one does.
- **[Installation](docs/installation.md)**: every install option, update and removal.
- **[Maintenance](docs/maintenance.md)**: where these files come from and how they are kept in sync.

## License

[Apache-2.0](LICENSE) — © 2026 Mathieu RIGARD. See also [NOTICE](NOTICE).
