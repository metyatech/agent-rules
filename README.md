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
`CLAUDE.md`. All checked-in rule and rationale Markdown files are generated
views; edit their Doorstop YAML items as described below.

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

## Doorstop rule requirements

`requirements/QAU*.yml` and `requirements/.doorstop.yml` are the authoritative
source for every module under `rules/` and `rationale/`. Treat all of those
Markdown files and `generated-rules.sha256` as generated views; do not edit
them directly. `QAU` is the document's legacy stable UID prefix, not a domain
classification. Never renumber an existing UID. Find the items for a module by
searching its repository-relative `module` value, such as
`module: rules/domains/course-docs/authoring.md`; follow an item's `rationale`
UID to find its rationale record. An absent rationale means no rationale has
been recorded or verified. Do not invent one. Preserve Markdown structure and
relative links from the generated file's location.

Set native Doorstop `normative: true` for prescriptive rules, including
imperatives, prohibitions, preferences, and binding policy or contract
definitions, even when the text has no explicit RFC compliance keyword. Use
`normative: false` only for headings, comments, examples, and genuinely
explanatory or context-only material. Rationale items remain non-normative.

Use the pinned Doorstop 3.2 API or CLI to add items and review changes. The CLI
creates the next available UID; then set a unique level and the required
`module` path, text, and normative status (and `rationale` UID only when
applicable) in the new YAML item. Keep levels sequential after the existing
items, with each module's items grouped in deterministic module-path order.
For example, from the `edit-rules` workspace:

```powershell
doorstop add QAU --noreorder --force --project .
# Edit the item: set level, module, text and normative status.
doorstop review --item --force QAU526 --project .
```

Use the UID reported by `doorstop add` in place of `QAU526`. Preserve the
existing module path when editing an item. Rationale items must remain
non-normative, active, nonempty, linked from a rule item in the corresponding
module, and contain only evidence and reasoning that has actually been
recorded. The existing shared rationale stays a single generated view.

From the workspace located by `edit-rules`, create and activate an authoring
environment, install the pinned dependency, then generate, verify, commit, and
apply:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r tools/requirements-doorstop.txt
python tools/publish_question_requirements.py
pwsh -NoProfile -File tools/verify.ps1
git add requirements/ rules/ rationale/ generated-rules.sha256
git commit -m "Update Doorstop-authored agent rules"
compose-agentsmd apply-rules
```

Use Python 3.13 or later. The verifier does not install Python dependencies;
activate the environment that contains Doorstop 3.2 first. To check every
generated Markdown view and the manifest without writing, run
`python tools/publish_question_requirements.py --check`. The manifest covers
all regular files under `requirements/`, the pinned generator and dependency
file, every rule module, and every existing rationale view; it detects
accidental staleness and is not an authenticity signature. `compose-agentsmd`
8.1.0 and later verifies this manifest before pushing or generating consumer
outputs and again after source synchronization. That preflight does not run the
Doorstop generator, so run the source verifier before committing and applying
the rules.

## Verification

Run `pwsh -NoProfile -File tools/verify.ps1`, also used by CI and
[.mwt/config.toml](.mwt/config.toml). With Python 3.13+ and the pinned Doorstop
dependency installed in the active environment, it checks the all-module
Doorstop projection and checksum manifest, strict Doorstop validity, isolated
Python projection tests, Node regression tests, profile data, the canonical
ruleset, the effective global token budget and read-only measurement, Markdown
lint (`markdownlint-cli@0.49.1`; MD013 disabled only for generated global
rules to avoid token-costly wrapping), and generated instruction freshness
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
