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

Run `compose-agentsmd edit-rules --root <consumer repo>` to locate the writable
source workspace and review the effective token budget and remaining margin.
Edit source modules or `agent-profiles.json`, never generated `AGENTS.md` or
`CLAUDE.md`. For the migrated question-authoring module, edit its Doorstop YAML
items as described below; the checked-in Markdown views are generated-only.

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

## Question-authoring requirements

The `requirements/QAU*.yml` items are the only editable source for
`rules/domains/education/question-authoring.md` and its shared rationale at
`rationale/domains/education/question-authoring.md`. Do not edit those Markdown
views or `generated-rules.sha256` directly. The `module` attribute is the
repository-relative output path: rule items use `rules/...`, and the rationale
record uses the matching `rationale/...` path. Rationale links remain relative
to the generated rationale file, so keep their targets valid from that location.
The two explanation requirements point to the rationale by Doorstop UID
`QAU031`; inspect the `rationale` value in the requirement item to follow that
UID to the shared rationale record.

From the workspace located by `edit-rules`, create and activate an authoring
environment, install the pinned dependency, then generate, verify, and apply:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r tools/requirements-doorstop.txt
python tools/publish_question_requirements.py
pwsh -NoProfile -File tools/verify.ps1
compose-agentsmd apply-rules
```

Use Python 3.13 or later. The verifier does not install Python dependencies;
activate the environment that contains Doorstop 3.2 first. To check the two
Markdown views and manifest without writing, run
`python tools/publish_question_requirements.py --check`. Other rule modules
remain edited as Markdown. The manifest covers all regular files under
`requirements/`, the pinned generator and dependency file, and both views; it
detects accidental staleness and is not an authenticity signature. The
automatic `compose-agentsmd` preflight for this manifest is not available yet,
so run the verifier manually before `apply-rules`.

## Verification

Run `pwsh -NoProfile -File tools/verify.ps1`, also used by CI and
[.mwt/config.toml](.mwt/config.toml). With Python 3.13+ and the pinned Doorstop
dependency installed in the active environment, it checks the question-
authoring projection and checksum manifest, strict Doorstop validity, the
isolated Python projection tests, Node regression tests, profile data, the
canonical ruleset, the effective global token budget and read-only measurement,
Markdown lint (`markdownlint-cli@0.49.1`), and generated instruction freshness
(`compose-agentsmd check`).

CI runs the full verifier in the required pinned `compose-agentsmd` job. The
main-branch compatibility job retains the Python authoring, Node regression,
and generated-freshness checks while `-ComposeCompatibilityOnly` skips only
Markdown lint, which remains in the pinned job. Both jobs cache npm downloads
using the checked-out composer lockfile, while `npm ci` still installs
dependencies on every run. Local verification defaults to the full check
sequence.

## Question and exam Markdown

Question, quiz, exam, and preparation-set authoring rules live in
[rules/domains/course-exams/markdown-qti-format.md](rules/domains/course-exams/markdown-qti-format.md).
Use Markdown questions and a manifest as sources, `markdown-to-qti` as the
only supported parser/compiler, and QTI packages for distribution. Legacy
`convert-exam-md-to-html` workflows are deprecated for new question authoring.
