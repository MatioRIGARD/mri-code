# Tier suggestions per step (not enforced, editable)

> The `mri-code-*` skills display a tier **suggestion** at the end of each step (never imposed).
> Principle: the **strong model** for architecture and reasoning, the **standard model** for
> high-volume code and mechanical work. Map the tiers to your harness's models — under Claude Code:
> weak = Haiku, standard = Sonnet, strong = Opus. Your instruction file may set another mapping.
>
> This table is about the model **you** run a step on, switched by hand. It is a separate axis from
> the tier a subagent receives, which comes from its agent definition (`agents/` in the mri-code repository) or from the
> model named at dispatch. Neither one reads this table. Reasoning effort is a third, separate
> setting: it never stands in for a tier.

| Step / skill | Task type | Suggested tier | Why |
|---|---|---|---|
| `mri-code-brainstorm` | ideation / framing | **strong model** | open-ended reasoning, challenge |
| `mri-code-forge` | adversarial pressure-test | **strong model** | multi-persona argumentation |
| `mri-code-design` | architecture | **strong model** | multi-file design, trade-offs |
| `mri-code-devplan` | planning | **strong model** | task breakdown, interfaces & contracts |
| `mri-code-elicit` | critique | **strong model** | depth of critique |
| `mri-code-adversarial-review` | document audit | **standard model**, fixed by the `doc-reviewer` agent it forks into | a fresh reader, not the author (W-018) |
| `mri-code-meta-prompt` | meta-prompting | **strong model** | precise reformulation |
| `mri-code-*-research` | web research | **standard model** | fast, sourced synthesis |
| `mri-code-scaffold-python` | mechanical | **standard model** | deterministic, little reasoning |
| `mri-code-implement` | high-volume code (TDD) | **standard model** | economical, iterative |
| `mri-code-debug` | debugging | **standard model**; **strong model** for a stubborn cause | short cycles |
| `mri-code-review` | code review method | **standard model** (**strong model** for a whole-branch review) | critical reading |
| `mri-code-finish` | git integration | any | mechanical |

Switch the session model the way your harness does; nothing here switches it for you.
