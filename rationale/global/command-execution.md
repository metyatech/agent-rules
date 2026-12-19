# Command execution rationale

Requirements: QAU399, QAU406 and QAU408 in
[command-execution.md](../../rules/global/command-execution.md).

## Transient tool failures

A temporary connection failure can prevent a tool from executing an operation.
During the command-rule review, two MCP initialization failures preceded a
successful retry of the same read-only operation. Confirming non-execution
before retrying and reconciling uncertain results addresses the separate risk
of repeating an operation that already took effect. The existing approval and
sandbox-specific failure rules remain unchanged.

## Windows shell selection

The user's current Windows workflow normally uses PowerShell directly. Some
commands, including the prescribed CGCL launch route, require cmd.exe for
their command syntax or launch method. The shell choice accommodates both
routes while retaining exit-code and failure propagation. This is an observed
workflow requirement, not a general empirical claim about shell quality.

## Sandbox defaults

The execution environment determines the available and configured sandbox
backend. The user rejected a global MXC default because that choice need not
be restated as an agent rule. The existing evidence-based escalation and
MXC-specific failure handling remain applicable.

## Token budget

The global budget already exceeds its advisory target. The approved changes
resolve concrete command-execution policy gaps without unrelated rule edits.
Their narrow, always-on scope is warranted because tool connection failures
and shell choice arise before task-specific procedures can be selected.
The rationale is separate from consumer instructions; the hard budget remains
enforced. This records user-approved operational policy, not an empirical
claim of improved agent adherence.

## Asynchronous command outcomes

Requirement: QAU398. User-approved clarification after early tool responses risked premature turn termination. Explicit outcome verification complements delivery rules. Small net growth above the advisory budget is justified because this cross-tool obligation must remain always-on; no lossless offset was identified in the affected module.
