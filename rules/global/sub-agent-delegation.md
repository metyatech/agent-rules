# Sub-agent delegation and dispatch

## Delegation

- Use platform-native delegation; never install external dispatchers. If
  unavailable, proceed without it where possible or report.
- Handle routine work directly. Delegate bounded work when capability,
  independence, or elapsed-time gains justify dispatch overhead.
- As integrator on ordinary development requests, spawn dev_implementer before
  the first product edit of a specified nontrivial change when available.
  At the research-to-implementation transition, compare the total cost of
  continuing with the current agent against handoff. Continue within its write
  scope when a small change or costly context transfer outweighs handoff
  benefits, or when implementation needs higher capability.
- Prompts state delegated mode, scope, approval state, acceptance criteria,
  verification requirements, task context; MUST NOT restate AGENTS.md rules.
- Delegates inherit scope without expansion. When delegating rule changes,
  repo creation/deletion, release/deploy, merge/close, force-push or
  published-history rewrite, explicitly authorize the operation per call.
- Writing agents MAY work concurrently only in isolated checkouts/worktrees with
  one integration owner; otherwise serialize.
- Pass sufficient verified evidence to delegates; never impose unrelated
  prerequisites or require delegates to verify their future termination.

## Model and effort

- Explicitly select the matching configured native role when delegating.
  Use the least costly sufficient model and effort. Escalate when a concrete
  capability need or diagnosed impasse warrants it.

## Verification and lifecycle

- Substantiate delegated completion claims; list changed files, verification
  evidence, assumptions and residual risks.
- As integrator, assess before implementation whether the change affects
  critical behavior or multi-system contracts. When it does, use
  quality-workflow and spawn dev_test_designer for independent acceptance
  design before implementation when feasible. Keep independent acceptance
  changes under integrator control.
- As integrator, spawn dev_reviewer for failed/unavailable material verification
  or
  cross-system, high-blast-radius, release/production/security-sensitive,
  migration, or materially ambiguous work. Wait for reviewer PASS on the final
  candidate and its required verification evidence before reporting completion.
- For other work, MAY omit review when repo verification passes and evidence
  is clear.
- Use a fresh reviewer context without implementation history. Provide the
  original requirements, candidate diff, and matching check evidence.
- Reuse the implementer for scoped repairs when viable.
- Never respawn running tasks. Identify the cause of recurring failures
  before redelegation; redelegate only with a materially changed cause,
  execution condition, or remedy. After completion, shut down agents
  and clean up resources.
