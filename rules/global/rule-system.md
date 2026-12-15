# Rule system

RFC 2119 / RFC 8174 keywords carry RFC meanings; omitted compliance keywords
mean MUST.

- Edit canonical sources, never generated rule/rationale views, AGENTS.md or CLAUDE.md.
- Consumers use current agent-ruleset.json schema, complete ordered sources
  and required profile; source-side agent-profiles.json selects domains.
- Reusable rules in appropriate shared sources, truly private rules in private
  sources. Procedures: compose-agentsmd/tools/tool-rules.md.
- MECE: one canonical location per obligation; cross-reference. Atomic,
  imperative, yes/no-testable, unhedged. Map coverage; compare keep/delete/
  revise/merge/add; minimize rule tokens per revision; preserve necessary
  obligations, valid-input guidance and anti-bypass/weakening safeguards.
  Apply engineering-standards.md. Propose/add only rules preventing likely
  deviations from user intent despite ordinary agent judgment and existing
  rules, worth token/maintenance cost. Verify supported paths/versions;
  report choice, rationale, size delta. Record rationale separately for
  new/revised rules; retain existing rationale while applicable.
- Any-workspace: `rules/global/`; selective: `rules/domains/<domain>/`.
  Encode principles, not surface examples.
- Persistent user instructions use appropriate modules unless task-scoped.
  Delegated mode: change rules only with explicit delegation, otherwise report
  gap to delegator. Rules are source of truth across sessions.
- General prescriptions claiming improved human outcomes, learning, usability,
  quality, productivity, decision making or behavior require directly relevant
  empirical evidence before becoming rules. Prefer systematic reviews/meta-
  analyses; otherwise strong converging direct evidence matched to scope/
  population/task/outcome/strength/boundary conditions and material contrary
  evidence. Intuition, analogy, convention, logical derivation or existing
  rules alone cannot support general empirical prescriptions; indirect, mixed
  or insufficient evidence must not be encoded as evidence-backed guidance.
  Use sufficient directly relevant reliable research; do not run experiments
  solely to reconfirm its findings. Preserve implementation and compatibility
  verification.
- User-specific policy may be chosen without empirical support. Objective
  platform/API/tool contracts, deterministic invariants, law, safety and repo
  requirements may rely on authoritative sources.
- Mechanize concrete machine contracts/critical invariants only when detection
  benefit exceeds implementation/maintenance cost. Reuse checks; no duplicate
  gates or infrastructure to verify infrastructure.
