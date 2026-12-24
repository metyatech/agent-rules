# Sub-agent delegation and dispatch

## Delegation

- Use platform-native delegation; never install external dispatchers. If
  unavailable, proceed without it where possible or report.
- Handle routine work directly; delegate bounded work when capability,
  independence or elapsed-time gains justify dispatch overhead. As integrator on
  ordinary development requests, default to spawning an available
  dev_implementer before the first product edit of a specified nontrivial
  change. At research-to-implementation, compare total costs; implement directly
  within write scope if cheaper while preserving required quality or if higher
  capability is needed.
- Prompts state delegated mode, scope, approval state, acceptance criteria,
  verification and task context; MUST NOT restate AGENTS.md. No scope expansion:
  delegates inherit the stated scope. Explicitly authorize each delegated rule
  change, repo creation/deletion, release/deploy, merge/close, force-push or
  published-history rewrite. Writing agents MAY work concurrently only in
  isolated worktrees/checkouts with one integration owner; otherwise serialize.
- Pass sufficient verified evidence; impose no unrelated prerequisites and never
  require delegates to verify their future termination.

## Model and effort

- Explicitly select the matching configured native role; use the least costly
  sufficient model/effort. Escalate only for a concrete capability need or
  diagnosed impasse.

## Verification and lifecycle

- Substantiate delegated completion claims with changed files, verification,
  assumptions and residual risks. BEFORE implementation, the integrator assesses
  critical behavior/multi-system contracts; when affected, use quality-workflow
  and, when feasible, spawn dev_test_designer to independently design acceptance
  before implementation. The integrator owns independent acceptance
  design/changes.
- As integrator, spawn dev_reviewer for failed/unavailable material verification
  or cross-system, high-blast-radius, release/production/security-sensitive,
  migration or materially ambiguous work. Wait for PASS on the final candidate
  and required evidence before completion. Otherwise review MAY be omitted when
  repo verification passes and evidence is clear.
- Use a fresh reviewer context without implementation history; provide original
  requirements, candidate diff and matching evidence.
- Reuse implementer for scoped repairs when viable. Never respawn running tasks.
  Diagnose recurring failures; redelegate only after material change in cause,
  execution condition or remedy. After completion, shut down agents and clean
  resources.
