---
name: mri-code-tdd
description: Use before implementing a feature, bug fix, refactor, or behavior change. Prove the focused test fails, make it pass with the smallest change, then run the repository verifier.
---

# mri-code-tdd

## Objective

Develop one observable behavior at a time through RED → GREEN → REFACTOR. Use focused project-native tests to prove the behavior change, then use prek for the repository's aggregated checks.

## Before implementation

1. Identify one behavior or bug symptom and the smallest test that demonstrates it.
2. Find the narrow project-native command that runs that test.
3. Prefer real code and observable outcomes. Use mocks only when the dependency cannot reasonably be exercised; when adding mocks or test utilities, read [testing-anti-patterns.md](testing-anti-patterns.md).

Do not write production behavior before establishing RED. Generated code and disposable spikes require explicit human agreement; discard spike code before starting the production cycle.

For a behavior-preserving refactor, establish a passing characterization baseline instead of manufacturing a failing test. Refactor in small steps and keep that baseline green.

## RED

1. Write one minimal test with a name that states the expected behavior.
2. Run only that test with the project's native test command.
3. Confirm that it fails because the behavior is missing or the bug is reproduced:
   - an assertion fails for the expected reason;
   - the test does not merely error because of syntax, imports, or setup;
   - the failure message relates to the intended behavior.
4. If the test passes immediately, revise it until it proves the missing behavior. Do not proceed to production code without a meaningful RED.

## GREEN

1. Make the smallest production change that satisfies the failing test.
2. Run the same focused command again.
3. If it fails, change the implementation. Do not weaken the test to manufacture GREEN. If the requirement or test was wrong, state the correction before changing it.
4. Confirm the focused test passes without unexpected warnings or errors.

## REFACTOR

1. Clean up only after GREEN; do not add behavior during refactoring.
2. Rerun the focused test after each meaningful cleanup.
3. At the end of a coherent cycle, run from the repository root, on the files changed so far:

```sh
uvx prek@0.5.2 run --refresh --files <changed files>
```

Never run it with an empty file list: that checks the whole repository. A prek result other than exit `0` is not a green gate. Repair the reported problem or report the verifier failure; never override its verdict.

Repeat the cycle for the next behavior.

## Before handoff

Rerun the same command on every file changed for the task, then apply `mri-code-verify` for final requirements review and the repository-wide `--all-files` verdict. Focused GREEN and changed-file checks do not replace final verification.

## Repository without prek configuration

If `<repo-root>/.pre-commit-config.yaml` is absent, keep the same RED → GREEN → REFACTOR cycle and run the repository's documented native lint, type-check, test, and build commands at the corresponding boundaries. State that no prek verdict was available.

If the configuration exists but prek cannot run, report a verifier failure rather than silently substituting a self-selected gate.
