## Scope of high-consequence runtime verification

Requirement: QAU502. User-approved clarification on 2026-12-18.
Limit E2E verification to journeys affected by the change, including
indirect effects. Unaffected journeys need not be retested solely because
the system has high-consequence features. Existing mandatory gates and
requirements for affected journeys remain unchanged.

## One-off recovery automation

Requirement: QAU499. User-approved clarification on 2026-12-24.
Assess operator availability and manual recoverability before automating recovery.
A one-off migration with an available operator and verified manual recovery
need not introduce automatic rollback merely to avoid manual intervention.
Budget exception: the approved 12-token clarification belongs beside the
existing recovery obligation; moving it to optional guidance would lose
always-on coverage. The hard budget remains satisfied.
