# Course Exam Markdown and QTI Format

## Common question format

- When creating or editing Markdown questions, quizzes, exams, or preparation
  question sets, use the common Markdown question format below. Small quizzes,
  exams, and preparation question collections share this format.
- Markdown question files live under `courses/<slug>/question-bank/`.

  Reusable weekly quiz questions live under
  `courses/<slug>/question-bank/quizzes/<group>/<question>.q.md`.

  Reusable exam (regular, preparation, retake) questions live under
  `courses/<slug>/question-bank/exams/<group>/<question>.q.md`.

  Reusable submission questions live under
  `courses/<slug>/question-bank/submissions/<group>/<question>.q.md`.

  For quizzes and exams, each `<group>` folder is an internal
  `course-exams` organizational unit for grouping related reusable questions.
  The group is independent of the optional `資料.repo` and `資料.path` metadata
  and MUST NOT be derived from them. When `資料` is present, `資料.path`
  records the actual repository-relative path of the material and is not
  limited to a particular file extension.

- markdown-to-qti is the only supported Markdown parser/compiler for question
  Markdown.
- The authoritative human/AI-edited sources are the question-bank Markdown
  question files plus the assessment manifest. The shared intermediate
  representation is the generated QTI package.
- Track publish workflows should treat the QTI package as the source artifact
  when publishing support is available.

```md
---
question_type: descriptive
time_budget_seconds: 180
---

# Title

## Prompt

...

## Explanation

...

## Scoring

- ブラケット記法を使う場面を説明している
- 2つの記法でプロパティを参照する関係を説明している
- キーの指定方法の違いを説明している
```

## Question frontmatter and sections

- `question_type` MUST be one of `descriptive`, `choice`, or `cloze`.
- Quiz and exam questions MUST contain `time_budget_seconds` as a positive
  safe integer or exact `unlimited`. Submission questions MAY omit it; when
  present, it MUST use one of those valid values.
- `## Type` MUST NOT be used. Put the type in `question_type` frontmatter
  instead.
- Cloze answers MUST use `{{answer}}` for exact answers or `{{/regex/}}` for
  regular-expression answers.
- `${...}` MUST NOT be used for cloze answers or any other answer placeholder.
- Cloze answer markers are active only in `question_type: cloze`.
- In descriptive and choice questions, `{{...}}` is ordinary text and MAY appear
  in language examples or code snippets.
- Use `question_type: cloze` when `{{...}}` is intended as a fill-in answer marker.
- `## Scoring`, when present, MUST contain top-level `- <criterion>` bullets.
  A criterion MAY have one `- Examples:` child indented two spaces, with one
  or more non-empty `- <example>` children indented four spaces; no other or
  deeper nesting is allowed. Examples
  are ordered, illustrative, non-exhaustive, and never scored. Only criteria
  count against manifest item `points`; an empty section or malformed example
  block is an error.
- Keep educational quality rules in the education domain separate from this
  operational Markdown/QTI format rule.

## Rich presentation authoring and QTI/Track preservation

- Markdown and normal raw HTML MAY be mixed in `## Prompt`, `## Options`,
  `## Scoring`, and `## Explanation`. Raw HTML is the generic first-class
  mechanism for authored presentation; do not invent special one-off markup
  syntax where ordinary HTML can express it.
- Ordinary generated QTI presentation MUST use standard HTML element names where
  representable by the QTI 3 content model. Reserve `qti-*` names for actual QTI
  structures and interactions.
- Retired qti-prefixed presentation aliases are FORBIDDEN. Do not restore or add
  backward-compatibility shims for them.
- Preserve representable authored hierarchy, nesting, preformatted whitespace,
  and attributes including `style`, `class`, `id`, `title`, `aria-*`, and
  `data-*`, subject to QTI/XML/content-model constraints. HTML comments are
  source-only notes and MUST be omitted from generated QTI.
- Markdown fenced code remains literal: HTML-looking source inside a fence is
  escaped and is not interpreted as raw HTML. Use raw `<pre><code>` when
  intentionally authoring nested rich markup inside displayed code; literal
  source markup inside that raw code MUST be entity-escaped while intentional
  nested presentation elements remain real HTML structure, and preformatted
  whitespace MUST remain exact.
- For choice questions, `## Options` task-list order determines choice order and
  checked state determines correctness. Do not manually prefix option text with
  display ordinals solely for numbering. Rich choice content MUST remain
  structured HTML.
- Use ordinary HTML, such as `span`, for styled inline markers or blanks instead
  of custom syntax.
- Scoring rubric criteria MUST use ordinary HTML `p` elements inside
  `qti-rubric-block view="scorer"`.
- Generated QTI is the presentation source for Track. QTI-to-Track conversion
  MUST remain structured and HTML-native, with no Markdown intermediate or
  Markdown reparsing; it MUST preserve rich choices, nested pre/code markup,
  images, tables, lists, links, headings, and preformatted whitespace where
  representable.
- QTI-to-Track entity handling MUST decode XML entities once to semantic text
  and escape once for Track HTML. It MUST NOT double-escape code text.

## Manifest format

- The manifest is `assessment.yaml`.
- Manifests MUST contain `items` and `time_limit_seconds`; they MAY contain `score_cap`.
- Standard assessment titles MUST be derived from course metadata only for
  exact standard paths under the canonical course/year/semester root:
  `quizzes/wNN/assessment.yaml` (two digits), or
  `exams/<exam>/<attempt>/assessment.yaml`, with `<exam>` matching
  `^\d*(midterm-exam|final-exam)$` and `<attempt>` matching
  `^\d*(preparation|regular|retake)(?:-(.+))?$`. Matching manifests MUST NOT
  contain `title`.
- All other valid assessment paths MUST contain an explicit string `title`
  that is not empty or whitespace-only. Preserve the title text as supplied.
- Exam paths MAY have one or more classification directories under `exams/`.
  Standard title matching MUST NOT restrict valid non-standard exam layouts.
  Existing canonical root, kind, reserved-directory, question-bank reference,
  and path safety requirements still apply.
- The manifest root MUST otherwise contain only path-appropriate `title`,
  required `time_limit_seconds`, optional `score_cap` and `submission: zip`,
  and `items`.
- `items` MUST be an array of objects.
- Each item MUST contain `id` and `ref`, and MAY contain `points`.
- `id` MUST match `/^[A-Za-z0-9][A-Za-z0-9_.:-]*$/` and MUST be unique within
  the manifest.
- `ref` MUST be a relative path from the manifest file's directory.
- `ref` MUST point within the same course's `question-bank/` subtree.
- `ref` MUST resolve to an existing file.
- `points`, when present, MUST be an array of positive integers.
- `points` length MUST equal the `## Scoring` bullet count in the referenced
  question.
- `points` is REQUIRED when the referenced question has a `## Scoring` section.
- `points` is FORBIDDEN when the referenced question does NOT have a `## Scoring`
  section.
- Scoring criterion IDs are FORBIDDEN. Scoring criterion text is NOT a key.
  Correspondence between a `## Scoring` bullet and its `points` entry is by array
  index only.
- The manifest `id` of an item is the QTI item XML filename and the QTI item
  identifier.
- Item order in the manifest is the assessment-test order.
- New manifests MUST declare `time_limit_seconds` as a positive safe integer,
  exact `sum`, or exact `unlimited`. For legacy source manifests only, runtime
  validation continues to accept an omitted limit: all item budgets present
  resolves to their sum, all absent resolves to unlimited, and a mixed set is
  an error. A finite value overrides item budgets; explicit unlimited remains
  unlimited. Sum requires every question budget, safely sums finite budgets,
  and resolves unlimited if any budget is unlimited, regardless of item order.
- Assessment validation MUST resolve the limit and reject invalid budgets or
  finite overflow. Staged manifests MUST contain the resolved value.
- `score_cap`, when present, MUST be a positive safe integer no greater than
  the safe sum of all manifest criterion points; at least one scored criterion
  is required. It limits the effective maximum without adding a criterion.
- Do not apply weekly quiz-specific fixed-window rules such as
  `DEFAULT_WINDOW_SECONDS` checks to the common format. Keep weekly quiz
  scheduling/publication policy in weekly quiz-specific rules only.

Example manifest:

```yaml
time_limit_seconds: 1200
items:
  - id: q1
    ref: ../../../../question-bank/exams/variables-comments-assignment/console-log-regular.q.md
    points: [2, 2, 1]
  - id: q2
    ref: ../../../../question-bank/exams/variables-comments-assignment/execution-order-regular.q.md
    points: [3, 2, 2]
  - id: q3
    ref: ../../../../question-bank/exams/variables-comments-assignment/debug-error-regular.q.md
```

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
- `資料` MAY be omitted. When present, it MUST contain exactly `repo` and
  `path`.
- When `資料` is present, `資料.repo` MUST use the `owner/name` form.
- When `資料` is present, `資料.path` MUST identify the actual material
  location and MUST pass the existing safe repository-relative,
  slash-separated path validation.
- The question-bank `<group>` remains independent of optional `資料` metadata.
- Quiz assessment manifests MUST reference questions under
  `question-bank/quizzes/`.
- Exam assessment manifests MUST reference questions under
  `question-bank/exams/`.
- Submission assessment manifests MUST reference questions under
  `question-bank/submissions/`.
- Validation MUST refuse cross-kind refs: quizzes may reference only
  `question-bank/quizzes/`, exams only `question-bank/exams/`, and submissions
  only `question-bank/submissions/`.
- Assessment-directory contents are defined in `repository-structure.md`.

## Assessment-kind requirements

- The supported assessment kinds are `quizzes`, `exams`, and `submissions`.
- All kinds support only the `descriptive`, `choice`, and `cloze`
  `question_type` values.
- Quiz and exam validation MUST require a non-empty `## Explanation` section
  and a valid `time_budget_seconds` as defined above. Submission questions MAY
  omit the budget; if present, it MUST be valid.
- `資料` MAY be omitted for quizzes, exams, and submissions. When present, it
  MUST contain exactly `repo` and `path`; the existing `owner/name` repository
  validation and safe relative-path validation apply.
- Quiz scoring and manifest `points` requirements remain as defined by the
  common scoring rules above.
- Exam validation MUST continue to require `## Scoring` and the corresponding
  manifest item `points` array.
- Submission question-bank and assessment validation MAY allow omitted
  `## Explanation`; when present, it MUST be non-empty.
- Submission questions MUST NOT contain `## Scoring`, and submission manifest
  items MUST NOT contain `points`.

## Preparation and regular exam pairing

- Pair preparation and regular exam questions by manifest item order.
  - Example: the first item in `1preparation/assessment.yaml` corresponds to the
    first item in `2regular/assessment.yaml`.
  - Example: the second item in `1preparation/assessment.yaml` corresponds to
    the second item in `2regular/assessment.yaml`.
- The paired manifest items MAY use different `id` and `ref` values, but their
  referenced questions MUST assess the same skill.
- Pair preparation and regular exam questions one-to-one by manifest item order;
  their item counts MUST match, and each pair MUST assess the same skill. Their
  `## Scoring` bullet wording and criterion counts MAY differ. Each question's
  manifest `points` array MUST independently match that question's own scoring
  bullet count.
- When using a note such as `本試験では`, write it for the paired regular exam
  question and clearly describe what changes in that paired regular exam
  question.
- Write preparation questions as surface-varied versions of the paired regular
  exam questions when students may view preparation materials during the exam.
  Change surface details such as values, strings, prompt text, conditions,
  ranges, examples, or output text while keeping the same assessed skill.
- Points live in each assessment manifest item `points` array and MAY differ
  between paired preparation and regular exam questions.
- Put the question intent at the beginning of `## Explanation`.
  - Example: `出題意図: ...`

## Legacy tooling

- `convert-exam-md-to-html` is legacy/deprecated. Do not use it for new
  Markdown question compilation, validation, preview, or publication flows.
- Migrate existing workflows toward `markdown-to-qti` output and QTI packages
  instead of HTML generated from exam Markdown.

## Backward compatibility

- There is no backward compatibility with the old `- N: ...` inline-point
  scoring form or the old string-item manifest format.
- There is no backward compatibility requirement for retired qti-prefixed
  presentation aliases.
- Validation MUST hard-fail on the old `- N: ...` scoring form, on string
  manifest items, and on a root `type` field.
