---
name: mri-code-forge
description: >-
  Pressure-test an idea through a panel of interrogating personas until it hardens, clarifies or
  dies cheaply; or rework an existing output through one critique method. Use when assumptions
  must be attacked or a draft deepened before it is kept.
---

# mri-code-forge — harden an idea (pressure-test)

> ┌─ mri devtools ─┐

FIXED persona panel; output folded into `brief.md`.

## Goal
Take a half-formed idea and **pressure-test it in conversation, while changing your mind is
still cheap**, until it becomes actionable with conviction — or gets rejected. The
main risk is what the user has **not yet examined**: unverified assumptions and
unresolved decisions become expensive problems later.

The goal is **better reasoning, not an artifact**. Strengthening, rejecting, or simply understanding
the idea better are all valid outcomes. Don't push the conversation toward "shall we
build it?".

**Lead with questions, not lecturing. One question at a time, press on the weak points, don't
let any vague claim slide.**

## Reworking an existing output
When the request is to deepen or critique an existing output (a brief section, a spec, a plan, a
decision, code) rather than a half-formed idea, skip the panel and the exits: read
`resources/elicit.md` (critique methods: Socratic, first principles, pre-mortem, red team...),
choose one method, apply it, and propose the improved version.

## Input / output
- Input: `docs/brief.md` (produced by the `mri-code-brainstorm` skill) or a direct idea.
- Output: depending on the verdict (see Exits) — update of `brief.md` + verdict in `progress.md`.

## Opening the session
Start by **scrutinizing the idea, not endorsing it**. Identify: (1) the idea, (2) the session goal
(clarify / test whether it holds / improve), (3) new idea or a change to an existing project (if
existing: which files?). Whatever is already clear from context: have it confirmed. Otherwise ask what's
missing, in order.

**Steering**: tell the user they can say **"attack this"**, **"defend this"**, **"switch
role"** at any time, or **name a persona** from the panel. In attack mode, don't endorse the idea:
look for contradictions, weak assumptions, failure cases. In defense, argue the strongest version.

## The forge
The goal sets the first move: *clarify* → pin down terms, boundaries, assumptions; *test* →
aim at the central claim first; *improve* → push each unresolved branch toward a concrete
decision.

- **One question at a time, in dependency order.** Include your assumption/best answer when it
  helps (a concrete proposal is easier to accept/reject/revise than an open question).
- **Don't assume the terms are precise.** Fuzzy/overloaded term → name the ambiguity and ask for a
  precise choice (don't let `user`, `buyer`, `payer` merge unless the idea requires it).
- **Existing project = the files are the truth.** Don't accept a label/summary as evidence;
  verify it yourself. Contradiction → stop and resolve it before continuing.
- **No flattery or comfort agreement**: they lower the pressure and lead to
  shallow reasoning. On each answer: either challenge the weak point, or build on the strong point — whichever
  helps most. In attack mode, never endorse the idea until the user ends
  the mode.
- **Capture as you go** (in your notes / the challenge section of the brief): each decision,
  assumption, flaw (`crack`), abandonment (`kill`), direction, and **lock** (`lock` = a hardened, settled
  idea, not to be reopened). Locks are what the brief is distilled from.

## The persona panel (FIXED — one persona per angle)
Each turn uses **one persona from the panel** whose expertise fits the current branch — **vary the
voice** every few turns, don't let a single one dominate. Combine two if useful. The user
can name one explicitly.

| Persona | Angle attacked |
|---|---|
| **The skeptical / pragmatic investor** | value, "who pays?", "why would it fail?" |
| **The novice user** | confusion, implicit assumptions, UX friction |
| **The attacker / red-team** | abuse, security, malicious edge cases |
| **The overloaded maintainer** | complexity cost, technical debt, feasibility |
| **The domain expert** | "that's not how this domain works" |

Play the personas in voice, name them, keep their viewpoints distinct. Don't let the session
become a panel debate: cross-examine what matters, then **synthesize into your next question**.

## Exits (3 valid states)
- **HARDENED** — the idea is stronger and precise enough to be used. **Distill into `brief.md`**
  (update/add a "Hardening" section: locked decisions, rejected options + reasons,
  surviving weak points). Extremely short, in substance; no conversation recap. → next: the
  `mri-code-design` skill. **Optional side-steps first** (suggest when relevant, then return to the flow):
  the `mri-code-research` skill (domain, market or technical mode) to close a knowledge gap,
  or the `mri-code-adversarial-review` skill to audit `brief.md` before designing.
- **KILLED** — the idea doesn't hold. Say so plainly, **note why** in `brief.md`. Finding out
  early is a win. → next: the `mri-code-brainstorm` skill (start over).
- **CLARIFIED** — better understood, but nothing to harden. Leave the notes as a trace; no
  handoff section. → next: the `mri-code-brainstorm` or `mri-code-design` skill depending on the user.

No HTML keepsake (stripped gadget). The `brief.md` carries the result. Write the document in the configured document language (see AGENTS.md).

## Tracking
- Start: `forge` `[~]` in `docs/progress.md`.
- End: `forge` `[x] → <HARDENED|CLARIFIED|KILLED>`, point to the next step.

---
**User input:** the user's request that invoked this skill

💡 **Suggested tier:** strong model (adversarial reasoning) — see `../mri-code-shared/models.md`.
