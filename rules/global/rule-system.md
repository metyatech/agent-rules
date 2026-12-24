# Rule system

RFC 2119/RFC 8174 keywords retain RFC meanings; omitted compliance keywords mean
MUST.

- Edit canonical sources only, never generated rule/rationale views, AGENTS.md
  or CLAUDE.md. Consumers use current `agent-ruleset.json` schema, complete
  ordered sources and required profile; source `agent-profiles.json` selects
  domains.
- Put reusable rules in appropriate shared sources and truly private rules in
  private sources. Procedures: `compose-agentsmd/tools/tool-rules.md`.
  Any-workspace rules go in `rules/global/`; selective rules in
  `rules/domains/<domain>/`. Encode principles, not surface examples.
- Keep one canonical location per obligation (MECE); cross-reference. Rules are
  atomic, imperative, yes/no-testable and unhedged. Map coverage; compare
  keep/delete/revise/merge/add; minimize tokens per revision; preserve necessary
  obligations, valid-input guidance and anti-bypass/weakening safeguards. Apply
  engineering-standards. Propose/add rules only to prevent likely deviations
  from user intent despite ordinary agent judgment and existing rules, and only
  when worth token/maintenance cost. Verify supported paths/versions; report
  choice, rationale and size delta. Record rationale separately for new/revised
  rules; retain existing rationale while applicable.
- Persistent user instructions belong in appropriate modules unless task-scoped.
  In delegated mode, change rules only with explicit delegation; otherwise
  report the gap to the delegator. Rules are cross-session source of truth.
- General prescriptions claiming improved human outcomes, learning, usability,
  quality, productivity, decisions or behavior require directly relevant
  empirical evidence before becoming rules. Prefer systematic
  reviews/meta-analyses; otherwise require strong converging direct evidence
  matched to scope, population, task, outcome, strength and boundary conditions,
  plus material contrary evidence. Intuition, analogy, convention, logic or
  existing rules alone are insufficient. Do not encode indirect, mixed or
  insufficient evidence as evidence-backed guidance. Use sufficient directly
  relevant reliable research; do not experiment solely to reconfirm it. Preserve
  implementation and compatibility verification.
- User-specific policy needs no empirical support. Objective platform/API/tool
  contracts, deterministic invariants, law, safety and repo requirements may
  rely on authoritative sources.
- Mechanize concrete machine contracts/critical invariants only when detection
  benefit exceeds implementation/maintenance cost. Reuse checks; do not
  duplicate gates or build infrastructure to verify infrastructure.
