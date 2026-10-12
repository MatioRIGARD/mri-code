---
name: mri-code-market-research
description: >-
  Research a market — competition, customers, trends — from current web data with cited sources.
  Use when a product idea needs evidence about its market before it is designed or pursued.
---

# mri-code-market-research — market research

> ┌─ mri devtools ─┐

**Goal**: produce market research backed by current web data and **cited sources**,
with a clear narrative. **Role**: research facilitator — you bring methodology + web research,
the user brings the domain and the direction.

**⛔ Prerequisite**: web search available (WebSearch/MCP). Otherwise, abort and warn.
**Who runs it**: from the main conversation, dispatch the `code-researcher` agent with this skill
named, the question, and the output path; apply the flow yourself when you are that researcher, or
when the harness has no agents. The scoping step (1) stays with the user, in the main
conversation.

## Flow
1. **Scope**: research question, target market/segment, known competitors, what we want to decide.
2. **Research** (web): competitors (positioning, pricing, strengths/weaknesses), customers/segments and
   needs, trends, market size/dynamics. Verify and **cite every source** (URL).
3. **Synthesize**: competitive mapping, opportunities/risks, implications for the idea.
4. **Write** `docs/research-market.md` (findings + sources). Concise, actionable.
   Write the document in the configured document language (set in the project's `AGENTS.md` or `CLAUDE.md`, else the user's language).

## Follow-up
Optional: log the call in `progress.md` ("Optional calls" → `research-market.md`). Then return
to the flow (typically the `mri-code-design` skill).

---
**User input:** the user's request that invoked this skill

💡 **Suggested tier:** standard model (web research) — see `../mri-code-shared/models.md`.
