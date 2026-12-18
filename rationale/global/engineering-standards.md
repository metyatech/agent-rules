TypeSafe documents a 64k-token per-request and 32k per-question limit:
https://docs.typesafe.ai/models. Observed Jevwire rank calls on broad
selections failed with max_tokens_exceeded, while semicolon-separated glob
patterns produced no_matches. The bounded-input and single-pattern guidance
addresses these failures without changing the pinned upstream package.

## User-centered system and workflow design

User-approved general policy, prompted by unnecessary manual roster,
checklist and file preparation proposals in an educational workflow.
Consider all affected users and operators rather than shifting work to
them for implementation convenience. Automation remains conditional on
reliability and lifecycle cost. The small advisory-budget increase is
justified by applicability across GUI, CLI, services and workflows;
GUI-only placement would omit other interfaces. No empirical outcome
claim is made.
