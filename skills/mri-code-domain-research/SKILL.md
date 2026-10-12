---
name: mri-code-domain-research
description: >-
  Research a domain or industry — expertise, terminology, patterns, regulatory constraints — from
  current web sources. Use when an idea or design depends on domain knowledge not yet established.
---

# mri-code-domain-research — domain research

> ┌─ mri devtools ─┐

**Goal**: acquire/validate expertise in an unfamiliar domain to avoid design mistakes.
**⛔ Prerequisite**: web search (WebSearch/MCP); otherwise abort and warn.
**Who runs it**: from the main conversation, dispatch the `code-researcher` agent with this skill
named, the question, and the output path; apply the flow yourself when you are that researcher, or
when the harness has no agents.

## Flow
1. **Scope**: the domain/industry, what we need to understand/validate.
2. **Research** (web, cited sources): key terminology and concepts, domain patterns and best practices,
   players/standards, constraints (regulatory, business), classic pitfalls.
3. **Synthesize**: glossary, domain rules, implications for the idea/design.
4. **Write** `docs/research-domain.md` (findings + sources).
   Write the document in the configured document language (set in the project's `AGENTS.md` or `CLAUDE.md`, else the user's language).

## Follow-up
Optional: log the call in `progress.md`. Return to the flow (typically the `mri-code-design` skill).

---
**User input:** the user's request that invoked this skill

💡 **Suggested tier:** standard model (web research) — see `../mri-code-shared/models.md`.
