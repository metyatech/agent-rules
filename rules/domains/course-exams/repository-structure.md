# Course Exams Repository Structure

- Course data MUST live under `courses/<slug>/`.
- Course directories under `courses/<slug>/` MUST contain source data and
  course-specific assessment content only.
- New course-local scripts, `package.json` files, lockfiles, verification
  wrappers, or workflow implementations MUST NOT be added under
  `courses/<slug>/`.
- Assessment workflow logic MUST live in root `scripts/`, root `docs/`, or `packages/assessment-tools/`.
- Course assessment source files MUST use the common migrated Markdown/QTI
  assessment format.
- An assessment directory MUST contain only `assessment.yaml`, `result/`, and
  optionally `track-map.yaml` when Track-published.
- The question-bank `ref` referenced by each manifest item is the only source of
  truth for question content.
- Weekly quiz, exam, and preparation-set behavior MUST be distinguished by
  workflow context, not by adding legacy manifest `type` fields.
- Operational exceptions for a single course MUST be documented in the course
  content itself or the task prompt, not by creating repo-local agent rule
  files.
- For future AI grading comparisons or benchmarks in this repository, follow
  `docs/research/README.md`: write a dated, anonymized aggregate report in
  `docs/research/` and link it from that index. Include the objective and
  selection method, exclusions and denominators; methods and input
  specifications, relevant endpoint and fixed model version; every baseline and
  variant, failures and unfavorable results; evaluation criteria, aggregate
  metrics, sample counts, coverage, unknowns and missing data; measured usage
  and estimated costs with their basis when available; limitations, adoption
  status, and the local-only evidence path and audit inventory.
- Keep Git research reports limited to anonymized aggregate methods and
  findings, and keep raw evidence local-only on the PC. Do not commit names,
  student IDs, email addresses, student responses, anonymous case keys,
  request/response payloads, or credentials; do not create a separate recording
  system.

## Question-bank layout

- `courses/<slug>/question-bank/` is the course question bank.
- Reusable weekly quiz questions live under
  `courses/<slug>/question-bank/quizzes/<group>/<question>.q.md`.
- Reusable exam (regular, preparation, retake) questions live under
  `courses/<slug>/question-bank/exams/<group>/<question>.q.md`.
- Reusable submission questions live under
  `courses/<slug>/question-bank/submissions/<group>/<question>.q.md`.
- A one-level `<group>` folder MUST be present. The group is an internal
  `course-exams` organizational unit and is independent of `資料.repo` and
  `資料.path`; it MUST NOT be derived from or matched against `資料.path`.
- `.q.md` files MUST live directly under
  `courses/<slug>/question-bank/quizzes/<group>/`,
  `courses/<slug>/question-bank/exams/<group>/`, or
  `courses/<slug>/question-bank/submissions/<group>/` — no nested
  subdirectories under a `<group>` folder, no flat `<question>.q.md` directly
  under a kind directory, no `imported/` or other intermediate directories.
- Validation MUST refuse cross-kind refs: quizzes may reference only
  `question-bank/quizzes/`, exams only `question-bank/exams/`, and submissions
  only `question-bank/submissions/`.

## Compilation and publication tooling

- markdown-to-qti is the only supported Markdown parser/compiler for question
  Markdown.
- The authoritative human/AI-edited sources are the question-bank Markdown
  question files plus the assessment manifest. The shared intermediate
  representation is the generated QTI package.
- Track publish workflows should treat the QTI package as the source artifact
  when publishing support is available.
- `convert-exam-md-to-html` is legacy/deprecated. Do not use it for new
  Markdown question compilation, validation, preview, or publication flows.
- Migrate existing workflows toward `markdown-to-qti` output and QTI packages
  instead of HTML generated from exam Markdown.
