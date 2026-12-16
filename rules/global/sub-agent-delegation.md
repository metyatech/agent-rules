# Sub-agent delegation and dispatch

## Delegation

- Use platform-native delegation; never install external dispatchers. If
  unavailable, proceed without it where possible or report.
- Handle routine work directly. Delegate bounded work when capability,
  independence, or elapsed-time gains justify dispatch overhead.
- Prompts state delegated mode, scope, approval state, acceptance criteria,
  verification requirements, task context; MUST NOT restate AGENTS.md rules.
- Delegates inherit scope without expansion. Per-call delegation
  REQUIRED for rule changes, repo creation/deletion, release/deploy,
  merge/close, force-push, published-history rewrite.
- Writing agents MAY work concurrently only in isolated checkouts/worktrees with
  one integration owner; otherwise serialize.
- Pass sufficient verified evidence to delegates; never impose unrelated
  prerequisites or require delegates to verify their future termination.

## Model and effort

- Prefer configured native roles and their model/effort. Use platform
  selectors when available. Choose the least costly sufficient model for
  bounded work. Use stronger models when judgment or a diagnosed impasse
  requires them. Preserve capability for non-trivial implementation and review.

## Verification and lifecycle

- Substantiate delegated completion claims; list changed files, verification
  evidence, assumptions and residual risks.
- For critical behavior changes or multi-system contracts, use quality-workflow
  and delegate independent acceptance design before implementation when
  feasible. Keep independent acceptance changes under integrator control.
- Delegate independent review and require PASS before completion for
  failed/unavailable verification or cross-system, high-blast-radius,
  release/production/security-sensitive, migration, or materially ambiguous
  work; otherwise MAY omit when repo verification passes and evidence is clear.
- Use a fresh reviewer context without implementation history. Provide the
  original requirements, candidate diff, and matching check evidence.
- Reuse the implementer for scoped repairs when viable.
- Never respawn running tasks. Identify the cause of recurring failures
  before redelegation; redelegate only with a materially changed cause,
  execution condition, or remedy. After completion, shut down agents
  and clean up resources.
