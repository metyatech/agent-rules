# Rule system rationale

## Canonical sources and traceability

Requirements: QAU487 and QAU490 in
[rule-system.md](../../rules/global/rule-system.md).

Doorstop YAML is the authoritative rule and rationale source. Editing generated
Markdown directly leaves the source unchanged and the projection and manifest
inconsistent. This is a repository/tool contract, not an empirical claim.

A module can contain several distinct obligations. The intended MECE constraint
is one canonical location per obligation, with cross-references rather than
duplicated obligations. This preserves the existing module structure.

Recording rationale separately preserves the reason for a new or revised rule
beyond the approval conversation, without adding it to consumer instructions.
Retaining applicable existing rationale preserves traceability. This is the
user-approved authoring policy; it does not establish empirical gains in agent
adherence.

The approved wording was estimated at five additional module tokens. A separate
rule update raised the effective global budget above the advisory target before
this change. This narrow exception preserves the approved clarification and
avoids altering unrelated obligations solely to offset its small cost. The
rationale remains outside the consumer instruction output, and the hard budget
continues to apply.
