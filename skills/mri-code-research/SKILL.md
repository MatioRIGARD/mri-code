---
name: mri-code-research
description: >-
  Research a domain, market or technical option from current web sources with cited sources; pick
  the mode first. Use when a design or idea depends on facts the repository does not settle. Not for
  a public data API: query that API directly.
---

# mri-code-research — domain, market and technical research

> ┌─ mri devtools ─┐

**Goal**: produce research backed by current web data and **cited sources**, with a clear
narrative. **Role**: research facilitator — you bring methodology + web research, the user brings
the domain and the direction.

**⛔ Prerequisite**: web search available (WebSearch/MCP). Otherwise, abort and warn.
**Who runs it**: from the main conversation, dispatch the `code-researcher` agent with this skill
named, the mode, the question, and the output path; apply the flow yourself when you are that
researcher, or when the harness has no agents. The scoping step (1) stays with the user, in the
main conversation.

## Modes

Pick one at the start from the question; when it fits none, ask. Say which mode you picked.

| Mode | Use when | Output |
|---|---|---|
| **domain** | acquire/validate expertise in an unfamiliar domain or industry to avoid design mistakes | `research-domain.md` |
| **market** | a product idea needs evidence about its market before it is designed or pursued | `research-market.md` |
| **technical** | assess feasibility and technical options before freezing the design | `research-technical.md` |

## Flow
1. **Scope** (by mode):
   - domain: the domain/industry, what we need to understand/validate;
   - market: research question, target market/segment, known competitors, what we want to decide;
   - technical: the technical question (feasibility, tech/library choice, integration, performance).
2. **Research** (web, **cite every source** with its URL):
   - domain: key terminology and concepts, domain patterns and best practices, players/standards,
     constraints (regulatory, business), classic pitfalls;
   - market: competitors (positioning, pricing, strengths/weaknesses), customers/segments and
     needs, trends, market size/dynamics;
   - technical: architecture options and trade-offs, candidate libraries/tools (maturity, license,
     community), integration patterns, known risks/limitations, benchmarks.
3. **Synthesize** (by mode):
   - domain: glossary, domain rules, implications for the idea/design;
   - market: competitive mapping, opportunities/risks, implications for the idea;
   - technical: comparison of options + reasoned recommendation.
4. **Write** `docs/research-<mode>.md` (findings + sources). Concise,
   actionable. Write the document in the configured document language (see AGENTS.md).

## Follow-up
Optional: log the call in `progress.md` ("Optional calls" → `research-<mode>.md`). Then return to
the flow (typically the `mri-code-design` skill).

---
**User input:** the user's request that invoked this skill

💡 **Suggested tier:** standard model (web research) — see `../mri-code-shared/models.md`.
