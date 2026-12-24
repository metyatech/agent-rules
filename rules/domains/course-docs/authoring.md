# Course Docs Authoring

- Course documentation content MUST be written for beginner learners in clear
  Japanese unless the task explicitly requests another language.
- Use shared `course-docs-platform` MDX components for page structure, learner
  actions, explanations, checks, exercises, answers, references, and recovery
  support.
- For all learner-facing content authoring, revision, and review, load and
  follow `tutorial-authoring` and its Course Docs platform reference.
- Learner-facing HTML examples MUST use normal HTML void elements without
  XHTML-style trailing slashes, such as `<input>` rather than `<input />`. This
  applies to HTML code fences and sample/complete files, not MDX/JSX components.

## Learner-facing Course Docs requirements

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
