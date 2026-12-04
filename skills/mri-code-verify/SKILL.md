---
name: mri-code-verify
description: Use before claiming code work complete, fixed, or passing. Run the repository's prek checks, inspect their fresh verdict, check the diff against the request, and report the actual state before commit or PR.
---

# mri-code-verify

## Objective

Require fresh evidence before reporting code work as complete. When the repository root has a `.pre-commit-config.yaml`, prek is authoritative for every check its packages declare: never override, soften, or infer its verdict.

## Workflow

1. Find the repository root with `git rev-parse --show-toplevel`. For a hosted project, run every Git and verification command from that project's own root.
2. Re-read the request and any approved plan. Turn the requirements into a short checklist.
3. Inspect the current status and diff. Separate changes made for this task from changes that were already present.
4. If `<repo-root>/.pre-commit-config.yaml` exists, run prek from the repository root:
   - use `uvx prek@0.5.2 run --refresh --files <changed files>` for a near-completion check when useful. Never run it with an empty file list: that checks the whole repository;
   - use `uvx prek@0.5.2 run --refresh --all-files` before a final completion claim, task completion, commit, or PR;
   - read the complete result and exit code from this verification pass. Any later code or configuration edit invalidates the affected evidence.
5. Interpret the prek result exactly:

| Result | Meaning | Required response |
|---|---|---|
| exit `0` | Declared checks passed | Continue with the requirements review. |
| exit `0`, every check `Skipped` | No package check covered the change | Report that the change was not checked. Do not call it PASS. |
| exit `1`, a check marked `Failed` | A declared check failed | Report the failure, repair it, and rerun. Do not claim completion. |
| exit `2`, or exit `1` with no check marked `Failed` | prek could not be obtained, could not run a check, or could not read a configuration | Report the verifier failure for human action. Do not claim completion. |

6. Check the request independently of the deterministic verdict:
   - every requested behavior is present;
   - the original bug symptom or acceptance case was exercised;
   - every level the task requires (`../mri-code-shared/testing-levels.md`) has its evidence: command, output, commit and target
     (local build or deployed URL). A required level without evidence makes the result NOT VERIFIED,
     never PASS. Replay the scenario cards the diff selects
     (`../mri-code-shared/testing-levels.md` § Scenario card);
   - no unrelated change was introduced;
   - documentation or generated output required by the repository was updated.
7. Report the exact command, verdict, relevant counts, and any remaining gap. Claim completion only when the final prek run returned `0` and the requirements checklist is complete.

## Repository without prek configuration

If `<repo-root>/.pre-commit-config.yaml` is absent:

1. Inspect the repository's documented test, lint, type-check, and build commands.
2. Run the complete project-native verification needed for the claim.
3. Report each command and result.
4. State explicitly that no prek verdict was available. Never describe native checks as a prek PASS.

If the configuration exists but prek cannot run, treat that as a verifier failure rather than silently replacing it with a self-selected command.
