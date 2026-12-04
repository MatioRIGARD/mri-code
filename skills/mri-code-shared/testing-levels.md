# Test levels — the single reference

Every mri-code step points here (`../mri-code-shared/testing-levels.md`): the constitution,
the plan, the implementation brief, the verifier, and the code agents. Nothing else defines
these levels.

## Unit

One function or class. Doubles allowed. Written test-first (`mri-code-tdd`).

## Component

One module with a double on a boundary (a fake daemon, a stubbed HTTP client). Useful, but it
is **not** an integration test, whatever its folder. Keep it under `tests/component/` or
`tests/unit/`, never `tests/integration/`.

## Integration

Both sides of a boundary are production code, started as in production, with nothing replaced
on that boundary: real processes, real names and identifiers, real lifecycle (create, resume,
stop). Lives under `tests/integration/`, where no double is accepted (`unittest.mock`, `mock`,
`pytest_mock`/`mocker`, `monkeypatch.setattr`/`setitem`/`delattr`/`delitem`; `monkeypatch.chdir`
and `setenv` stay allowed), and a repository check may refuse it. Use an OS-assigned port
or a Unix socket and a state directory under `tmp_path`; stop every process the test started.

## Functional

The behavior the user sees, through the real interface (web via Playwright, app, CLI), on a
freshly built instance or on the deployed target. Two layers:

1. **Script**, committed and replayed at no token cost: visibility, enabled state, labels,
   position, the right text, the real record on disk or in the database, and a screenshot
   compared to an approved reference (`toHaveScreenshot`). Flutter: drive it through the
   accessibility tree.
2. **Look**: the agent inspects screenshots only for a new or changed screen, or when a
   screenshot comparison flags a difference. The user's acceptance freezes the reference.

## Choosing the levels

Decide per task, in the plan, and record it on the task (`Levels:`):

- the task crosses a process boundary (CLI ↔ daemon, service ↔ service, app ↔ API) →
  **integration** required;
- the task changes what the user sees or does → **functional** required;
- otherwise → **unit** is enough.

Unit tests stay mandatory under the other levels. When in doubt, take the higher level.

## Verified fakes

A double of one of our own components is allowed only if the same test suite also runs against
the real component. Without that suite, replace the fake with the real component or move the
test out of `tests/integration/`.

## Scenario card

One card per user-visible behavior: `tests/scenarios/<name>.md`. The agent writes it; the user
validates it when they accept the feature.

```markdown
---
status: draft            # draft | validated
approved_sha256: ""      # sha256 of the body below the front matter, set at validation
covers: [src/pkg/module.py, app/lib/screen/]   # code paths whose change replays this card
script: tests/functional/test_<name>.py        # the committed script derived from the card
---
# <area>-<behavior>
## User's words
> the user's request, quoted verbatim — never paraphrased
## Pre-state
## Steps        (intent + the real label the user sees)
## Expected     (per step, and what makes it FAIL)
## Evidence     (screenshots, output, record checked)
## Cleanup
```

When the user validates a card, set `status: validated` and record in `approved_sha256` the
sha256 of its body below the front matter; use the repository's card tool when it has one
(`scenario_cards.py approve <card>`). Never edit a `validated` card: a repository check may
compare its body to `approved_sha256`; a change goes back to the user. Replay only the cards
whose `covers:` paths the diff touches (`scenario_cards.py select $(git diff --name-only
master...HEAD)` with that tool, from the repository root); you may add cards to that list,
never remove one. Replay them all (`select --all`) before a major release.

## Writing a new test

Start from a model, never from a blank file: `../mri-code-shared/templates/tests/`.

| Level | Model | Goes to |
| --- | --- | --- |
| Integration | `test_integration.py` | `tests/integration/test_<boundary>.py` |
| Functional, web or app | `test_functional_web.py` + `scenario.md` | `tests/functional/test_<card>.py`, `tests/scenarios/<card>.md` |
| Functional, CLI | `test_functional_cli.py` + `scenario.md` | same |
| Replay script (hosted project) | `run.sh` | `tests/functional/run.sh` |

1. Copy the model and replace every `__PLACEHOLDER__`. The test states only its scenario:
   real processes, isolated state, terminal sessions, browser page and screenshot comparison
   come from the project's test kit when it has one, such as `mri-testkit` (fixtures
   `mri_stack`, `terminal_session`, `web_page`; its `README.md` lists them and the pitfalls
   they absorb). If the kit lacks a piece two tests would share, add it to the kit, not to the
   test.
2. Load the kit: a package adds it to its `dev` group; a project without one replays through
   its `run.sh`, which loads the kit from `__TESTKIT_PATH__` (or `MRI_TESTKIT`).
3. Wait with `wait_until`, never a bare `sleep`; keep the model's `pytest.mark.timeout`.
4. Prove it red: break the behavior on purpose (one line), see the test fail with a clear
   message, restore, see it green. Then replay it several times in a row: a test green once
   is not yet a test.
5. Functional: the card is written before the script; the reference screenshot
   (`MRI_E2E_UPDATE_REFERENCE=1`) and the card are committed once the user accepted them.

Run folders (logs, screenshots, `diff.png`) stay under `MRI_E2E_STATE`, or the kit's
default output folder.

## Coverage marking

Each requirement in the plan carries its planned and achieved coverage: `UNIT-ONLY` (proved by
unit or component tests only), `PARTIAL` (some required level missing), `FULL` (every required
level proved). Anything short of `FULL` on a task that requires more is reported as such.
