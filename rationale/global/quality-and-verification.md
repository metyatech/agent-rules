## Mandatory gates and exact equality

Requirements: QAU459 and QAU462 in
[quality-and-verification.md](../../rules/global/quality-and-verification.md).

The existing [ci-and-billing.md](../../rules/global/ci-and-billing.md)
exception permits waiver of commit/push/release blocking only under its
explicit billing-limit evidence and passing local-gate conditions. QAU459
recognizes applicable rules' explicit exceptions without creating any new
exception, waiving other gates, or permitting weaker verification.

The [README](../../README.md) requires generated rule and rationale views
and their manifest to match the authoritative Doorstop sources.
[writing-and-documentation.md](../../rules/global/writing-and-documentation.md)
requires exact reproduction and verification of user-approved text. Exact
equality is a contract in these cases, not incidental freezing of prose.
Machine identifiers and protocol strings remain eligible when their exact
equality is required.

These user-approved consistency corrections resolve conflicts among
always-on requirements without adding a new obligation. The small token
growth above the advisory target is justified by the narrow clarification
at the canonical decision point; the existing verification and projection
mechanisms remain sufficient. No empirical quality claim is made.

## Agent-run verification before user testing

QAU461 adds the user-approved verification policy after repeated Varg
avatar VR checks were requested without first attempting executable
Animator checks. Static inspection had not established runtime behavior.
The policy limits manual user testing to residual coverage and retains
risk-proportionate verification. The narrow clarification warrants an
advisory-budget exception because it addresses an observed failure at
the existing verification decision point without new infrastructure.

Reusable regression tests belong to the target project, even when execution needs a disposable environment. User-approved after Varg tests were initially isolated from the maintained project. One-off probes remain disposable.

## Existing test necessity

QAU458 records the user's test-speed policy after the CGCL audit initially
assumed all existing tests must remain. Remove only unnecessary coverage
while preserving sufficient assurance and mandatory gates. The narrow
clarification warrants an advisory-budget exception; no new gate is needed.
