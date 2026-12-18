# Course Exam Question Authoring

- Before creating a new weekly quiz question, search the owning course's
  existing `question-bank/quizzes/` for questions that assess the same taught
  target.
- The system-derived title of a weekly quiz stored under `quizzes/wXX/`
  MUST be `<year> <official course name> 第XX回小テスト`, with the quiz number
  matching `wXX` (for example, `w01` uses `第1回小テスト`). Do not use an
  off-by-one quiz number in the title.
- Standard exam titles MUST be system-derived as
  `<year> <official course name> <individual title><optional section>`, where
  the individual title is `【本番】中間試験`, `【練習】中間試験`, `【再試験】中間試験`, `【本番】定期試験`,
  `【練習】定期試験`, or `【再試験】定期試験` according to the canonical assessment path.
  Optional exam sections such as `（学科）` or `（実技）` are appended only when the
  course metadata defines that section.
- Before drafting or revising exam questions, identify the exam type, target
  lesson and covered range; inspect the relevant `syllabus-data` entries and
  actual material files they reference, including sources specified by the user.
  Limit assessment to the verified taught scope at the exam.
- For midterm and regular-term exams, including preparation and retake versions,
  inspect the matching `progress.yaml` records for the entire covered lesson
  range and cross-check the actually taught sections, textbook pages, examples,
  and exercises against the syllabus and source materials before drafting or
  revising the exam. A syllabus plan or the presence of a source file does not
  establish that all its content was taught. If actual progress is missing or
  ambiguous, confirm the relevant taught scope with the teacher instead of
  assuming the syllabus was completed.
- Apply the verified taught-scope boundary to every assessed requirement and
  student-facing artifact: prompts, answer keys and `## Explanation` examples,
  starter files and TODOs, and `## Scoring` criteria. Check specific APIs,
  syntax, options, and implementation patterns, not only the broad topic, so
  that no untaught technique is required or presented as the expected solution.
- If the required syllabus entries or actual material files cannot be found,
  report the missing source instead of creating questions from general subject
  knowledge.
- In this course context, a midterm exam is held in lesson 7 and assesses
  lessons 1 through 6.
- In this course context, a regular term exam is held in lesson 14 and assesses
  lessons 1 through 13.
- A regular term exam MUST emphasize lessons 7 through 13 more than lessons 1
  through 6 unless the user explicitly specifies a different weighting.
- A question's `time_budget_seconds` estimates answer workload. Change an
  existing budget only for a material workload change or explicit teacher
  instruction, not solely because the assessment kind changes.
- For approved assessment reuse, preserve question content,
  scoring criteria, points, and timing except for explicitly
  requested changes. Correct historical assessments only
  within authorized scope.
- Confirm the effective maximum score and time limit.
  Use `score_cap` when capped scoring is intended.
- Match the effective maximum score to the exam's full score.
- Default midterm limits: 20 points and 20 minutes per
  allocated class period. Default regular-term limits:
  80 points and 60 minutes. Explicit teacher instructions,
  including unlimited timing, override these defaults.
- For beginner course exams, write questions that students can answer when they
  can solve the course exercises for the taught scope.
- When the user specifies that certain skills are more important for continuing
  later classes, assign higher scoring weight to those skills.
- Distribute exam points across the important taught targets and avoid
  overrepresenting one surface pattern unless the user explicitly prioritizes
  it.
- Before writing each question, decide its `出題意図`. Write the question so that it
  tests that intent.
- Put `出題意図` at the beginning of `## Explanation`.
- Make each question self-contained across its prompt, options, code
  examples, and explanation: define all answer-relevant objects, variables,
  initial states, constraints, and references; never refer to absent code or
  figures. Identify action and processing targets unambiguously in the prompt
  using names, displayed content, or other distinguishing context, without
  revealing the assessed solution. Remove redundant introductions, repeated
  conditions, and restatements without losing facts needed for a unique answer.
  Explanations MUST give the decisive reasoning, not merely repeat the answer.
- In beginner programming questions, property/method expressions MUST show
  their owning object in prompts, options, examples, and explanations.
  `classList.add()` and `classList.remove('show')` are insufficient even if
  prose names the element; use `notice.classList.add('show')` with `notice`
  defined. Only explicit code-completion blanks may omit the part being tested
  when surrounding code establishes the full receiver. Do not add untaught
  boilerplate or rewrite valid standalone global functions.
- Preparation and regular exams MUST have the same number of questions.
  Questions with the same question number MUST assess the same knowledge or
  skill, even when their specific content differs.
- Corresponding preparation, regular, and retake exam questions MUST have
  identical `## Scoring` criterion text, count, and order. Manifest item
  `points` MAY differ.
- When using a note such as `本試験では`, write it for the paired regular exam
  question and clearly describe what changes in that paired regular exam
  question.
- Write preparation questions as surface-varied versions of the paired regular
  exam questions when students may view preparation materials during the exam.
  Change surface details such as values, strings, prompt text, conditions,
  ranges, examples, or output text while keeping the same assessed skill.
- When `## Scoring` is disclosed to examinees, each bullet MUST name one concise,
  independently gradeable achievement. It MUST NOT reveal the concrete correct
  answer by itself, such as the correct option, code, property or value,
  identifier, or specific expected output. Prefer abstract, observable wording
  such as `適切なセレクタを選んでいる`, `位置の基準となる要素を特定できている`,
  or `位置関係を正しく説明している`.
- For a single-correct-answer multiple-choice question (`question_type: choice`),
  `## Scoring` MUST contain exactly one bullet with the exact wording
  `正しい選択肢を選んでいる`. Award all item points for a correct choice and
  zero for an incorrect choice. The scoring bullet MUST NOT reveal the correct
  option. Apply this rule to new or modified questions; do not rewrite existing
  questions solely to standardize this rubric.
- Put the correct answer and its reasoning in `## Explanation`, not in
  student-visible `## Scoring` bullets.
- When an exam task requires a browser-viewable completed example, provide a
  working demo with behavior equivalent to the assessed result. Treat published
  HTML, CSS, JavaScript, WebAssembly, and other client assets as inspectable;
  do not publish the assessed answer script or a solution that can be copied
  directly into the assessment starter. Use a separate implementation or DOM
  boundary so the demo demonstrates the result without serving as the answer.
- Verify that the published demo behaves as specified, and that paired
  preparation and regular-exam starters resist direct answer-script copying
  while still assessing the same intended skill.
