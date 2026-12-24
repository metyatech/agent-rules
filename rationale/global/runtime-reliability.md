## Scope of high-consequence runtime verification

Requirement: QAU502. User-approved clarification on 2026-12-18.
Limit E2E verification to journeys affected by the change, including
indirect effects. Unaffected journeys need not be retested solely because
the system has high-consequence features. Existing mandatory gates and
requirements for affected journeys remain unchanged.

## One-off recovery automation

User-approved clarification on 2026-12-24. Assess operator availability and
manual recoverability when deciding whether automated recovery is necessary.
A one-off migration with an available operator and a verified manual recovery
path need not introduce automatic rollback merely to avoid manual intervention.
