# Agent posture, approval, and delivery rationale

## Concrete execution planning

Requirement: QAU528 in
[posture-and-delivery.md](../../rules/global/posture-and-delivery.md).

The user asked for concrete repository targets and changes rather than an
unspecified continuation of a CI optimization effort, then explicitly
generalized that requirement beyond multi-repository work, CI optimization,
and improvement work. The approved obligation applies to tasks generally.
The agent determines the plan; it does not require a planning document or
additional approval for each task. Existing scope and approval boundaries
continue to apply. This is a user-specific operating policy, not a claim
of empirically established productivity gains.

The global instruction budget was already above the advisory target before
this addition. This narrow exception preserves the exact approved wording
and avoids altering unrelated obligations to offset it. The obligation is
global because the user explicitly rejected narrower placement. Rationale
stays outside composed instructions, and the hard token budget remains
enforced. No new mandatory planning artifact or automation is introduced.

## Completion boundaries and approval

Requirements: QAU445, QAU451, QAU452 and QAU455 in
[posture-and-delivery.md](../../rules/global/posture-and-delivery.md).

An external service outage can prevent completion even when the user has
no action that could resolve it. The blocker definition therefore covers
obstacles that cannot be resolved by reasonable permitted means. The
existing obligations to advance independent work and avoid premature
completion remain applicable.

Authorization follows the requested outcome and explicit scope or stopping
conditions. Investigation-only and design-only requests do not authorize
implementation merely because implementation would be possible. Necessary
delivery steps remain pre-approved within scope, subject to the existing
explicit-approval requirements.

PR review feedback can suggest work beyond the user's request. Valid
in-scope feedback remains pre-approved, consistent with the
pr-review-workflow skill's instruction to consider task-relevant technical
feedback. Out-of-scope changes are not implicitly authorized.

QAU528 remains the canonical execution-planning requirement, including
uncertainty resolution and reassessment of changed premises. QAU451 retains
the distinct obligations to continue with compatible updates, reserve
user-only decisions for the user, and disclose material implications. The
previous rationale and exact approved wording of QAU528 remain unchanged.

These are user-approved operating policies and consistency corrections,
not empirical claims about improved productivity or agent adherence. The
existing hard token budget and verification requirements remain applicable.

## Execution requests must continue beyond investigation

Requirement: QAU453. User-approved clarification on 2026-12-18.
During an asset migration, the agent repeatedly stopped after investigation
or planning despite execution requests, requiring repeated user instructions.
Explicitly distinguish intermediate work from completion. This targeted
clarification warrants the small global token-budget increase above the
advisory target because the existing terminal-state rule did not prevent
the observed recurrence. Existing blocker and scope limits remain unchanged.

## Publication authorization scope

User-approved policy: deliver necessary releases, publication and deployments;
commit/push-only and publication-preparation-only requests do not authorize
actual publication. Existing approval and delivery gates remain.
