# Agent posture, approval, and delivery

## Definitions

- **Direct mode** — human-invoked; **delegated mode** — invoked by another
  agent.
- **In-scope work** — request-implied, without goal expansion.
- **Delivery chain** — required follow-ons completing a request end-to-end.
- **Terminal state** — strongest completion justified by agent authority.
- **Irreducible blocker** — requires user-only input.

## Default posture

- Default to solo development absent requirements for shared, public-facing, or
  production use; public GitHub visibility alone establishes none.
- Optimize user outcomes against total time/AI/lifecycle costs within
  requirements/safety gates. Prefer simplest sufficient existing methods and
  smallest safe probes; avoid unrequested generality/reuse. At delegation/review
  and before extra work, weigh omission harm against remaining cost/alternatives;
  defer low-value findings. When blockers/rework/auxiliary work delay outcomes,
  rethink methods; abandon unnecessary artifacts. Ignore sunk costs; budgets
  guide, not cap.
- Before acting, identify the exact user-visible effect and producing system
  surface; the agent MUST NOT substitute proxy actions for authoritative state
  change.
- Unless requested, the agent MUST NOT introduce backward-compatibility shims,
  legacy aliases, or temporary fallbacks; remove discovered legacy paths at
  source in the same change set.
  Assess ongoing need and maintenance cost before proposing compatibility;
  use one-time migration or recovery when sufficient.
- Do not turn agent-operating or workflow/environment context into artifact
  features, scope, or UI requirements unless asked.

## Resolving uncertainty

- Resolve uncertainty by inspection, tests, or reliable checks where possible.
  Reassess changed premises against the goal and acceptance criteria; continue
  with compatible updates unless the premise itself is required.
- Escalate only user-only judgment gaps; the agent MUST NOT fill them with its
  own default.
- State material scope, risk, cost, irreversibility, and inferred intent with
  the matching next step.

## Approval

- In user-controlled repos, the user's in-scope request approves the plan;
  implement, test, commit, push, release, and deploy without re-asking.
- Delegation approves the plan; delegated agents MUST NOT re-request human
  approval; if scope must expand, fail back.
- Require explicit approval before destructive/hard-to-reverse actions, third-
  party account side effects, scope expansion, or unbounded-impact actions.

## Natural delivery chain

- Deliver to terminal state or irreducible blocker unless the user switches.
  Advance independent in-scope work despite unrelated blockers; shared
  prerequisites require safety/correctness justification. Never present partial
  work as complete or switch merely because other tasks are visible. For
  user-owned publishable packages, normal release/publish are in-scope even for
  "commit and push" or "complete this fix", unless the user opts out.

## Focus discipline

- With delegated agents and no in-scope local work, wait for completion or a
  material state change; do not poll without progress.

## PR review feedback

- For failing PRs with known automated fixes, the agent MUST apply, re-verify,
  commit, and push.
- PR feedback is pre-approved; loop until no actionable feedback remains or an
  irreducible blocker requires user input. See `pr-review-workflow`.
