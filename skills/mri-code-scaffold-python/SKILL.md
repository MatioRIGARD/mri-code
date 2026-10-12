---
name: mri-code-scaffold-python
description: Use when initializing/scaffolding the Python project structure (uv + ruff + pytest + mypy, src/ layout) from the mri-code-shared python-uv template, once the spec and plan are ready and before writing feature code. Respects the mri-code constitution.
---

# mri-code-scaffold-python — scaffold a Python project (uv + ruff + pytest)

> ┌─ mri devtools ─┐

Generate the structure of a Python project from `../mri-code-shared/templates/python-uv/`, respecting
`../mri-code-shared/constitution.md` (both paths relative to this skill's directory). To be used **after** the spec and plan, **before** writing feature code.

## Before starting
1. **Read `../mri-code-shared/constitution.md`**: apply its stack and conventions. If they differ from the template,
   the constitution wins — adapt the generated files accordingly.
2. Determine two names (derive them from the spec, otherwise ask the user):
   - `PROJECT_NAME`: distribution name (may contain dashes), e.g. `todo-api`.
   - `PACKAGE_NAME`: Python import name, `snake_case`, e.g. `todo_api`.
   - `PROJECT_DESCRIPTION`: one sentence.

## Procedure
The project is generated **at the project's git root**.
Do **not** overwrite any existing file: if a target file already exists (e.g. `README.md`,
`.gitignore`), keep the existing one and flag it to the user.

> ⚠️ **Never run `sed -i` across the repo root.** The token substitution must happen in an **isolated
> staging copy** — otherwise it rewrites the shared template source (`mri-code-shared/templates/`), the
> skills that document these tokens, and your own files, poisoning
> every future scaffold. Render in staging, then copy the finished project in without overwriting.

> ⚠️ **Respect your environment's guardrails.** If your instructions forbid the system temp
> directory, `mv`, `rm -rf` or `xargs ... sed -i`, adapt: stage in the scratch directory they name,
> copy with `cp -a`/`cp -n` instead of renaming, loop over literal paths, and leave the staging
> copy in place rather than deleting it.

```bash
# From the target project's git root. Adapt the 3 variables, SKILL_DIR and, if needed, STAGE.
PROJECT_NAME="todo-api"
PACKAGE_NAME="todo_api"
PROJECT_DESCRIPTION="Small todo API."   # avoid the '/' character (sed delimiter)

SKILL_DIR="<absolute path of this skill's directory>"
SRC="$SKILL_DIR/../mri-code-shared/templates/python-uv"
STAGE="$(mktemp -d)/scaffold_stage_$PACKAGE_NAME"   # or the scratch directory your instructions name

# 1) Render the template in an ISOLATED staging dir. Substitution can only ever touch this copy.
mkdir -p "$STAGE"
cp -r "$SRC/." "$STAGE/"                       # includes hidden files

# 2) Materialize the real package dir INSIDE the stage — copy, never `mv`. The __PACKAGE_NAME__ placeholder is left behind in the stage;
#    step 4 copies only the renamed dir out, so the placeholder never reaches the project.
if [ -d "$STAGE/src/__PACKAGE_NAME__" ]; then
  mkdir -p "$STAGE/src/$PACKAGE_NAME"
  cp -a "$STAGE/src/__PACKAGE_NAME__/." "$STAGE/src/$PACKAGE_NAME/"
fi

# 3) Substitute the tokens, one staged file at a time, with a plain loop over literal paths.
for f in "$STAGE/README.md" "$STAGE/pyproject.toml" "$STAGE/.env.example" \
         "$STAGE/.pre-commit-config.yaml" "$STAGE/src/$PACKAGE_NAME/__init__.py" \
         "$STAGE/tests/test_smoke.py"; do
  [ -f "$f" ] || continue
  sed -i \
    -e "s/__PROJECT_DESCRIPTION__/$PROJECT_DESCRIPTION/g" \
    -e "s/__PROJECT_NAME__/$PROJECT_NAME/g" \
    -e "s/__PACKAGE_NAME__/$PACKAGE_NAME/g" \
    "$f"
done

# 4) Copy the rendered project into the target root WITHOUT overwriting existing files. Copy the
#    renamed package dir explicitly ("$STAGE/src/$PACKAGE_NAME") rather than the whole "$STAGE/."
#    — the latter would also drag the leftover "$STAGE/src/__PACKAGE_NAME__" placeholder in.
cp -n "$STAGE"/.env.example "$STAGE"/.pre-commit-config.yaml "$STAGE"/.python-version \
      "$STAGE"/README.md "$STAGE"/pyproject.toml .
mkdir -p "src/$PACKAGE_NAME" tests
cp -n "$STAGE/src/$PACKAGE_NAME/"* "src/$PACKAGE_NAME/"
cp -n "$STAGE/tests/"* tests/

# 5) The staging copy is no longer needed; remove it only if your instructions allow it.
```

## Verification (mandatory before continuing)
```bash
uv sync                 # creates the env + installs the dev dependencies
uv run pytest -q        # the smoke test must pass (green)
uv run ruff check .     # clean lint
```
- If `pytest` or `ruff` fail, **fix before** moving on to implementation.
- Check that **no** placeholder token remains in the **generated project** — exclude the agent and skill dirs,
  whose template/skill sources keep the placeholders on purpose:
  `grep -rn '__P[A-Z_]*__' . --include='*.py' --include='*.toml' --exclude-dir=.sdd --exclude-dir=.claude --exclude-dir=.agents --exclude-dir=.git --exclude-dir=.venv`
  must be empty.

## Next
Move on to implementation **in TDD** via the **`mri-code-implement`** skill (skill `mri-code-tdd` per task), feature by feature,
translating the **spec's acceptance criteria** into tests that fail first.

---
**User input:** the user's request that invoked this skill

💡 **Suggested tier:** standard model (mechanical) — see `../mri-code-shared/models.md`.
