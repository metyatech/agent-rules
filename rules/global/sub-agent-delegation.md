# Sub-agent delegation and dispatch

## Delegation

- Use platform-native delegation; never install external dispatchers. If
  unavailable, proceed without it where possible or report.
- Prompts state delegated mode, scope, approval state, acceptance criteria,
  verification requirements, task context; MUST NOT restate AGENTS.md rules.
- Delegates inherit delegator's scope; MUST NOT expand it. Per-call delegation
  REQUIRED for rule changes, repo creation/deletion, release/deploy,
  merge/close, force-push, published-history rewrite.
- Writing agents MAY work concurrently only in isolated checkouts/worktrees with
  one integration owner; otherwise serialize.
- Pass sufficient previously verified evidence to delegated agents. Require
  revalidation only when the evidence may have changed or a distinct risk
  remains. Do not impose prerequisites unrelated to the authorized operation
  or require a delegated agent to verify its own future termination.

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
- Do not respawn a task while its agent runs. After completion, shut down its
  agents and clean up their resources.
