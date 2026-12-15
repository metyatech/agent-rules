# Agent Rules

Public rule modules consumed by `compose-agentsmd`.

## Structure

- `agent-profiles.json`: maps profiles to domain lists.
- `rules/global/`: always-on rules shared across agent environments.
- `rules/domains/`: profile-selected conditional rules.
- `tests/`: repository verification.

Use task skills for procedures only when invocation is guaranteed. Never move
mandatory global rules out of scope to save tokens. Skill behavior belongs in
each `skill-*` repository; this repository does not install, resolve, or
trigger skills.
The `skill` domain contains rules for skill repositories.

Keep reusable rules here; genuinely private rules belong in
`agent-rules-private`.

## Consuming repository ruleset

```json
{
  "sources": ["github:metyatech/agent-rules"],
  "profile": "course-docs",
  "output": "AGENTS.md"
}
```

Consumers MUST select domains through a profile, not directly, and MUST NOT
use `extra` or `agent-rules-local`.

## Updating rules

Run `compose-agentsmd edit-rules --root <consumer repo>` to locate editable
sources and review the effective token budget and remaining margin. Edit only
source modules or `agent-profiles.json`, never generated
`AGENTS.md` or `CLAUDE.md`.

Use `compose-agentsmd check-budget --root <agent-rules repo> --json` for
read-only measurements during edits; it does not clone, fetch, push, or write.
The hard limit is 8000 tokens; aim near the advisory target of 7000.

Above 7000 tokens, normally offset new always-on obligations in the same
patch with at least equal lossless deduplication (net growth <= 0). Otherwise
record an explicit
exception rationale and sustainable placement/mechanisation. Preserve required
obligations. This is an authoring practice, not an additional CI gate.

Run the verifier below before `compose-agentsmd apply-rules`, which independently
enforces the hard limit before pushing or regenerating outputs.

## Verification

Run `pwsh -NoProfile -File tools/verify.ps1`, also used by CI and
[.mwt/config.toml](.mwt/config.toml). It checks profile data, the canonical
ruleset, the effective global token budget and read-only measurement, Markdown
lint (`markdownlint-cli@0.49.1`), and generated instruction freshness
(`compose-agentsmd check`).

CI runs this full verifier in the required pinned `compose-agentsmd` job. The
main-branch compatibility job runs the same Node and generated-freshness checks
with `-ComposeCompatibilityOnly`; Markdown lint remains in the pinned job. Both
jobs cache npm downloads using the checked-out composer lockfile, while `npm
ci` still installs dependencies on every run. Local verification defaults to
the full check sequence.

## Question and exam Markdown

Question, quiz, exam, and preparation-set authoring rules live in
[rules/domains/course-exams/markdown-qti-format.md](rules/domains/course-exams/markdown-qti-format.md).
Use Markdown questions and a manifest as sources, `markdown-to-qti` as the
only supported parser/compiler, and QTI packages for distribution. Legacy
`convert-exam-md-to-html` workflows are deprecated for new question authoring.
