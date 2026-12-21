# Command execution rationale

Requirements: QAU399, QAU406, QAU408 and QAU409 in
[command-execution.md](../../rules/global/command-execution.md).

## Transient tool failures

A temporary connection failure can prevent a tool from executing an operation.
During the command-rule review, two MCP initialization failures preceded a
successful retry of the same read-only operation. Confirming non-execution
before retrying and reconciling uncertain results addresses the separate risk
of repeating an operation that already took effect. The approval and
sandbox-specific failure rules distinguish pre-escalation from post-failure
approval and require uncertain outcomes to be reconciled.

## Windows shell selection

The user's current Windows workflow normally uses PowerShell directly. Some
commands, including the prescribed CGCL launch route, require cmd.exe for
their command syntax or launch method. The shell choice accommodates both
routes while retaining exit-code and failure propagation. This is an observed
workflow requirement, not a general empirical claim about shell quality.

## Sandbox defaults

The execution environment determines the available and configured sandbox
backend. The user rejected a global MXC default because that choice need not
be restated as an agent rule. Pre-escalation remains tied to evidence from a
materially matching operation and environment. After a failure, native
approval is required when the operation's resource boundary or behavior,
in context, makes the sandbox a reasonable possible cause not adequately
explained by ordinary application-level causes, subject to unsafe-action,
unreconciled non-idempotent-state, and unavailable or forbidden-approval
exceptions. No error signature is required; contextual evidence, rather than
a label alone, determines whether the sandbox is a plausible cause. This
records the user-approved operational policy, not new empirical evidence.

## Token budget

The global budget already exceeds its advisory target. The approved changes
resolve concrete command-execution policy gaps without unrelated rule edits.
Their always-on scope is warranted because tool connection failures, sandbox
boundary decisions and shell choice arise before task-specific procedures
can be selected. No lossless offset was identified; the approved sandbox
decision must be available at command time.
The rationale is separate from consumer instructions; the hard budget remains
enforced. This records user-approved operational policy, not an empirical
claim of improved agent adherence.

## Asynchronous command outcomes

Requirement: QAU398. User-approved clarification after early tool responses risked premature turn termination. Explicit outcome verification complements delivery rules. Small net growth above the advisory budget is justified because this cross-tool obligation must remain always-on; no lossless offset was identified in the affected module.

## Unintended GUI launches

Requirement: QAU398. User-approved policy after UVCS CLI comparisons
opened GUI diff windows. Always-on prevention applies across tools;
non-GUI comparisons remain allowed. The small budget increase is justified
because launch behavior must be checked before task-specific execution.
