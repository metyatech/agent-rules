# Sub-agent delegation and dispatch

## Delegation

- Use platform-native delegation; never install external dispatchers. If
  unavailable, proceed without it where possible or report.
- Prompts state delegated mode, scope, approval state, acceptance criteria,
  verification requirements, task context; MUST NOT restate AGENTS.md rules.
- Delegates inherit scope without expansion. Per-call delegation
  REQUIRED for rule changes, repo creation/deletion, release/deploy,
  merge/close, force-push, published-history rewrite.
- Writing agents MAY work concurrently only in isolated checkouts/worktrees with
  one integration owner; otherwise serialize.
- Pass sufficient verified evidence to delegates; require revalidation
  only if it may have changed or a distinct risk remains. Never impose
  unrelated prerequisites or require delegates to verify their own
  future termination.

## Model and effort

- Specify model/effort only when platform exposes selectors. Non-trivial
  implementation/review MUST NOT use clearly weaker models solely to save
  cost. Bounded lookup/read-only or trivial low-blast-radius work MAY use lower
  effort without accuracy loss.

## Verification and lifecycle

- Delegated completion claims require evidence. Results list changed files,
  verification evidence, assumptions, residual risks.
- Require independent PASS review before completion for failed/unavailable
  verification or cross-system, high-blast-radius, release/production/security-
  sensitive, migration, or materially ambiguous work; otherwise MAY omit when
  repo verification passes and evidence is clear.
- Never respawn running tasks. Identify the cause of recurring failures
  before redelegation; redelegate only with a materially changed cause,
  execution condition, or remedy. After completion, shut down agents
  and clean up resources.
