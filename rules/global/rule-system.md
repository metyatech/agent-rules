# Rule system

RFC 2119 / RFC 8174 keywords carry their RFC meanings; omitted compliance
keywords mean MUST.

## Composition

- Never edit generated `AGENTS.md` or `CLAUDE.md` directly.
- Consumers MUST use the current `agent-ruleset.json` schema, declaring complete
  ordered `sources` and the required `profile`; source-side `agent-profiles.json`
  selects domains.
- Put reusable rules in appropriate shared sources; keep truly private rules in
  private sources. compose-agentsmd procedures: `compose-agentsmd/tools/tool-rules.md`.

## Authoring

- MECE (one obligation/module; cross-reference), atomic, imperative,
  yes/no-testable, unhedged. Map coverage; compare keep/delete/revise/merge/add;
  minimize total rule tokens on every revision, preserving necessary obligations,
  valid-input guidance and anti-bypass/weakening safeguards.
  Apply `engineering-standards.md`;
  add only gaps worth token/maintenance cost. Verify supported paths/versions;
  report choice, rationale, size delta.
- Put any-workspace rules in `rules/global/` and selective rules in
  `rules/domains/<domain>/`; encode principles, not surface examples.
- Persistent user instructions MUST use appropriate modules unless task-scoped.
  In delegated mode, change rules only with explicit delegation; otherwise report
  the gap to the delegator.
- Rules are the source of truth across sessions.

## Research provenance

- General prescriptions claiming improved human outcomes, learning, usability,
  quality, productivity, decision making, or behavior MUST have directly
  relevant empirical evidence before becoming rules.
- Prefer systematic reviews/meta-analyses; otherwise require strong, converging
  direct evidence matched to scope/population/task/outcome/strength/boundary
  conditions and material contrary evidence.
- Intuition, analogy, convention, logical derivation, or existing rules alone
  MUST NOT support general empirical prescriptions; indirect, mixed, or
  insufficient evidence MUST NOT be encoded as evidence-backed guidance.
- User-specific policy may be chosen without empirical support. Objective
  platform/API/tool contracts, deterministic invariants, law, safety requirements,
  and repo contracts may instead rely on authoritative sources.

## Mechanisation

- Mechanize concrete machine contracts or critical invariants only when detection
  benefit exceeds implementation/maintenance cost. Reuse checks; no duplicate
  gates or infrastructure to verify infrastructure.
