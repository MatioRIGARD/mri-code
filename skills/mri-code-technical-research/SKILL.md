---
name: mri-code-technical-research
description: >-
  Research technical feasibility, architecture options, libraries, and integration patterns from
  current sources. Use when a design choice depends on facts about technologies the repository
  does not settle.
---

# mri-code-technical-research — technical research

> ┌─ mri devtools ─┐

**Goal**: assess feasibility and technical options (before freezing the design).
**⛔ Prerequisite**: web search (WebSearch/MCP); otherwise abort and warn.
**Who runs it**: from the main conversation, dispatch the `code-researcher` agent with this skill
named, the question, and the output path; apply the flow yourself when you are that researcher, or
when the harness has no agents.

## Flow
1. **Scope**: the technical question (feasibility, tech/library choice, integration, performance).
2. **Research** (web, cited sources): architecture options and trade-offs, candidate libraries/tools
   (maturity, license, community), integration patterns, known risks/limitations, benchmarks.
3. **Synthesize**: comparison of options + reasoned recommendation.
4. **Write** `docs/research-technical.md` (findings + sources).
   Write the document in the configured document language (set in the project's `AGENTS.md` or `CLAUDE.md`, else the user's language).

## Follow-up
Optional: log the call in `progress.md`. Return to the flow (typically the `mri-code-design` skill).

---
**User input:** the user's request that invoked this skill

💡 **Suggested tier:** standard model (web research) — see `../mri-code-shared/models.md`.
