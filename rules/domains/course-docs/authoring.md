# Course Docs Authoring

- Course documentation content MUST be written for beginner learners in clear
  Japanese unless the task explicitly requests another language.
- Use shared `course-docs-platform` MDX components for page structure, learner
  actions, explanations, checks, exercises, answers, references, and recovery
  support.
- For all learner-facing content authoring, revision, and review, load and
  follow `tutorial-authoring` and its Course Docs platform reference.
  `<Instruction>` and `<ProblemSolving>` are Learning System stage markers,
  not general-purpose containers.
- Section `goal` is optional learner-facing orientation at every depth,
  including Event-bearing Sections; its presence is not Evidence.
- Learner-facing HTML examples MUST use normal HTML void elements without
  XHTML-style trailing slashes, such as `<input>` rather than `<input />`. This
  applies to HTML code fences and sample/complete files, not MDX/JSX components.
- Course docs MUST NOT use `<Solution>` or `authoringMode`.
- Treat learner-visible content as Course Docs content regardless of storage
  format or path.
  Prompts, labels, code context, feedback, explanations, and visible state text
  in JSON/YAML/TypeScript fixtures, Bundle source, test fixtures, or generated
  source MUST follow the same learner-facing authoring rules as
  MDX. A file under a test directory is not exempt merely because it is also
  used as fixture data.

## Research provenance

- Before making pedagogical rules, use `tutorial-authoring`'s `R`/`S`/`L`/`U`
  provenance and research foundation, including its evidence and inference-chain
  requirements. Keep local contracts explicit; unresolved research does not
  justify empirical prescriptions. Gather evidence or label choices local or
  experimental.

## Learning System contract

- A Learning Unit is a canonical objective or capability with a stable ID.
  Define each Unit exactly once in the course-root `learning-units.yaml`; do not
  duplicate its `objective` in MDX.
- Units MAY have parent-child hierarchy. The platform derives Composite status
  for Units with children and Leaf status for Units without children. A
  Composite MAY have no direct Event; each Leaf MUST have Learning Event
  coverage.
- A Learning Event is one occurrence of how the learner learns targeted Units.
  Represent it with metadata on an existing `<Section>`. One Event MUST be
  contained in one MDX page; do not reuse an Event ID across pages or nest
  Event-bearing Sections.
- A Page is a display/distribution unit, not a Learning Unit. Derive course
  progression from the ordered Learning Events; do not maintain a separate
  Learning Plan or teacher lesson graph.
- Event metadata uses `eventId`, `targets`, and `phase`; `pattern` is required
  only for an initial Event. `strategy="productive-failure"` is optional and
  valid only for an initial, problem-solving-first Event.
- Valid `phase` values are `initial`, `practice`, `retrieval`, and `transfer`.
  Initial Events MUST set `pattern` to `instruction-first` or
  `problem-solving-first`; non-initial Events MUST NOT set `pattern`.
- Initial Events MUST use `<Instruction>` and `<ProblemSolving>` as explicit
  stage markers, each as a direct child of the Event Section. Markers MUST NOT
  appear outside an initial Event, inside non-initial Events, or nest inside one
  another.
- Order the stage markers to match `pattern`: Instruction before ProblemSolving
  for `instruction-first`, and ProblemSolving before Instruction for
  `problem-solving-first`.
- Do not treat Productive Failure as another name for problem-solving-first.
  Follow the platform metadata contract without inventing an agent-side semantic
  test for whether an Event qualifies.

## Tasks and aligned evidence

- Exercise and QuickCheck tasks MUST present the problem, then zero or more
  `<Hint>` blocks, then exactly one `<Answer>` block.
- The first Hint SHOULD avoid unnecessarily revealing the answer immediately.
  Multiple Hints MAY become progressively stronger or more explicit.
- Hints SHOULD default to material already covered in this or a guaranteed
  earlier lesson. Hints MAY explicitly teach new information; they MUST NOT
  require unfamiliar information as already known without explaining it.
- Answers MUST provide feedback that lets learners understand correctness.
  Answers MAY be concise for simple, self-explanatory tasks when additional
  explanation adds no learning value. Explain the reasoning or address a likely
  misconception when it helps the learner; do not invent a misconception.
- When present, Hints MUST be non-empty direct children of the task before its
  final Answer.
- Exercise is a task/container format, not a learning phase. Near-copy and
  routine application tasks MAY use `<Exercise>`; the component name alone does
  not make a task transfer.
- In Learning System content, bind objective evidence with metadata-only
  `<Evidence>` around an existing learner-facing surface when an explicit
  evidence mapping is needed. Allowed surfaces are `<Verify>`, `<QuickCheck>`,
  `<Checkpoint>`, and `<Exercise>`; `demonstrates` is `application`,
  `retrieval`, or `transfer`.
- Do not infer evidence kind from a component name. `<Recovery>` is not an
  Evidence surface. `<Evidence>` supplies a binding; it is not assessment UI.
- For the local Course Docs `phase="transfer"`, use a deliberately strict
  operational criterion: the learner MUST select and adapt a learned principle
  under meaningfully changed conditions. Changing only values, names, or
  materials in a near-copy does not satisfy this local phase criterion.
  This is a Course Docs contract, not a universal scientific definition of
  transfer; research also studies near transfer under smaller changes.
- Design appropriate evidence for Unit objectives at suitable points in the
  Event/course progression; do not require Section-local closure.
  Choose assessment surfaces based on needed evidence: `<Verify>` for
  observable state,
  `<QuickCheck>` for retrieval or understanding, `<Checkpoint>` for a
  multi-condition milestone, or `<Exercise>` for application or transfer tasks.
  This is a selection guide; component type alone does not determine evidence
  kind.
- Immediate success shows current performance, not durable mastery. Later
  recurrence alone does not establish distributed practice. Do not model spacing
  or interleaving as a single Event attribute.
- `<Recovery>` supports error diagnosis and recovery; it is not learning-goal
  closure. The platform currently reports missing explicit objective evidence as
  a note; do not describe that note as an enforced build failure.
- Do not impose a fixed page-wide order for QuickCheck, Exercise, and extension
  exercises; place tasks where they support the learner's progression.
- Exercise headings SHOULD identify the task; numbering is optional, for
  example `### 演習1：価格だけ色を変える`. Extension headings MUST make the
  extension task explicit. Exercise statements MUST give the expected result,
  success criteria, and enough context to start without guessing. Extension
  exercises MUST be optional and not required for base lesson completion.

## Learner-facing Course Docs requirements

- For novice-facing explanations outside initial instruction, do not make later
  material necessary to decode earlier prose.
- Exact literal values, identifiers, and metaphors may appear before their
  meaning is explained; explain them before relying on the learner to know what
  they mean.
- The prompt, nearby instructions, and control labels MAY establish task meaning
  together using only context already introduced. Missing or mismatched task
  meaning is an authoring/validation defect; see `repository-and-site.md` for
  the runtime fallback contract.
- Do not replace learner responses with detached summaries merely for renderer
  uniformity.
- Informative tutorial visuals MUST have text alternatives appropriate to their
  role. For complex annotated screenshots or diagrams, use short `alt` text for
  purpose/identity and put the detailed equivalent in adjacent learner-visible
  text or another long-description mechanism.
- Screenshot annotation text and images of text MUST meet WCAG 2.2 SC 1.4.3
  contrast: 4.5:1 for normal text and 3:1 for large text. Meaningful non-text
  callout shapes and UI-state indicators MUST meet the applicable 3:1 non-text
  contrast requirement. Prefer real text over images of text when practical.
- When a dynamic action changes a status without moving focus, make applicable
  status messages programmatically available under WCAG 2.2 SC 4.1.3. This does
  not require narrating the same state in visible prose when the interface
  already communicates it and the sentence adds no instructional value.
- For a single-line learner response with one confirm/apply action, prefer
  native form semantics so Enter submits through the same validation and state
  transition as the visible submit button. Do not hand-roll Enter handling that
  submits during IME composition; Enter used to confirm Japanese, Chinese, or
  Korean IME composition must not prematurely submit the response. If custom
  handling is needed, account for composition. Do not generalize this rule to
  multiline textareas or standard checkbox/radio interactions. This is
  web-platform/usability guidance, not a learning-science rule (WHATWG HTML Standard,
  [implicit form submission](https://html.spec.whatwg.org/multipage/form-control-infrastructure.html#implicit-submission)).
