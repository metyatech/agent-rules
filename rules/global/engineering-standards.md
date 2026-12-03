# Engineering and design standards

## Tooling and dependencies

- Prefer maintained upstream tools; verify existing solutions before custom logic.
  Use deterministic checks and exact path/symbol/string search. Narrow 12+ source
  candidates via semantic `jev_rank` (paths/globs), then relevance-based `jev_pick`
  within the supplied list.
- Use `jev_decide` only for plan-changing choices among 2–6 plausible options,
  with evidence/user priorities; retain `ask_user`, `investigate`, `none`.
  Use `jev_verify` for specific claims against direct evidence, `jev_navigate`
  for supported multi-step browser work.
- Never use Jev for generation, multi-hop reasoning, deep patch correctness
  review, deterministic test/build/Git/version/hash/CI facts or repeat decisions
  on unchanged evidence. Optional: completion/generic next-step judgments.
  Low confidence/invalid/escape results/service failure: stronger reasoner or
  ask a person.

## Unreal Blueprint graph capture

- Use `ue-graph-capture` first for all Blueprint graph images supported by
  its installed version. Never reimplement supported capture via direct
  GraphPrinter automation, editor UI automation, Win32 window capture, custom
  WebSocket bridges, or similar; use fallbacks only for unsupported surfaces
  (e.g. Timeline/Widget Designer in `0.1.0`).

## System design

- Use clear dependency direction, shallow control flow, intention-revealing
  names, and centralized change points where they reduce real defects or change
  cost. Fix root causes and remove obsolete code in the affected scope.
- Unify equivalent concepts across targets; share logic, isolate target-specific
  differences in inputs/config.
- Manage/distribute interdependent tool files as one reusable bundle, not
  individually enumerated files.
- Preserve last-known-good until replacement validates. On failure, reconcile
  effects, tear down resources, verify cleanup/recoverability; leave no partial
  state. Risky updates/syncs/migrations/self-updates/generated-runtime replacements:
  validate off-path only if direct staged verification is insufficient; cut over
  narrowly.
- Retained multi-step recovery: persist durable state for deterministic
  resume/reconcile; isolate failed stages from authoritative paths, bound retention
  and retry cleanup. One-offs: prefer existing recovery, authoritative state and
  minimal records; require concrete need for automated rollback, transaction
  journals or recovery infrastructure.

## API surfaces

- Prefer native SDKs/stable APIs; isolate unavoidable unstable ones; externalize
  large strings/templates.
- Never commit build artifacts; align artifact dirs with `.gitignore`.

## Feature, restriction, and diagnostic design

- Justify feature/restriction changes and retention by concrete needs, reachable
  failures, existing guarantees, cost/benefit and harm to valid flows. Prohibit
  only plausible/selectable, concretely harmful paths not already prevented.
  Inspect constraints; prefer sufficient removal/generalization over special
  cases; remove obsolete restrictions/redundant checks. Validate appropriate
  boundaries; preserve specified behavior and input-shape/authorization/
  state-transition validation. Explain behavior/purpose/removal impact for users.
- Preserve structured diagnostic IDs verbatim (including unknown non-empty IDs);
  never genericize unregistered IDs. Escape line-safely/reversibly (actual
  newlines vs literal backslashes); validate known/unknown/missing IDs and
  control characters. Never mandate unconditional disclosure of exception
  messages or sensitive tokens.
- Retain original investigation-relevant local diagnostics without needless
  omission/summarization/masking; honor data protection. Automatically
  rotate/clean recurring logs with age/total-size bounds.

## Automated test isolation and user-data protection

- Tests/fixtures/mocks MUST NOT mutate real user data/config, credentials/tokens,
  browser profiles, or auth/session files. Home/app-data defaults remain real
  until redirected to test-owned paths.
- Inject a unique test-owned temp root for stateful paths (missing-file defaults,
  fallbacks, login/retry callbacks); validate resolved targets within it BEFORE
  any test write. Mocked reads cannot prevent production-default writes by
  callbacks. Prefer injected paths/isolated subprocesses over shared home/config
  changes in concurrent tests; isolate targets before destructive tests.
- Test regressions for original fallback writes; verify unchanged user state
  without exposing secrets or sensitive file contents.

## Repository hygiene

- Never commit or require in tests/CI task/review/build/verification-only evidence
  (reports, screenshots, logs, result JSON). Keep it in OS temp or untracked temp.
  Source, tests, config, reproducibility fixtures and product/distribution
  artifacts may remain under the repo contract.

## Quality tooling and CI

- Reuse formatters required by repo/toolchain or useful for generated-output
  consistency or diff noise; do not add one for AI style/readability or cause
  formatting-only churn.
- Add analyzers/lint only for correctness or architecture gaps missed by
  compiler/type checks, tests, or review; prefer existing relevant rules.
- Markdown lint requires human-edited documents and a real structural, rendering,
  or readability need.
- No default hooks: add only for evidenced recurring misses or risks better
  prevented before commit than by existing checks; keep them lightweight and
  staged-file scoped. CI MUST NOT mutate the repository. Used
  GitHub Actions `push`/`pull_request` jobs retain
  `timeout-minutes: 10`; optimize before a user-approved extension, capped at 15.
  Run longer checks manually. Keep within included usage unless paid spend is
  approved; estimate monthly cost from billable time, frequency, and runner rates
  for CI changes/audits. See `code-quality-setup`.

## GitHub Actions runtime currency

- GitHub Actions JavaScript actions MUST use GitHub's current GA Node major;
  migration windows require documented opt-in; remove when obsolete.
  Procedure: `code-quality-setup`.
- Fix runtime deprecation annotations in the same change. Do not pin workflows,
  action metadata, or setup actions to deprecated runtime majors unless the user
  explicitly requests it and documents the risk.

## Visual verification

- Visually verify UI, layout, generated document, image, screenshot, slide,
  PDF, and other rendered-output changes before concluding.
- Personal-only UI needs no new accessibility harness by default; scale checks
  by exposure and requirements (see `gui-standards`).

## Environment portability

- Never introduce machine-specific environments; use relative paths/config.
  Lifecycle hooks must succeed on clean machines; regenerate lockfiles on
  manifest changes. Agent-owned temp files: OS temp unless explicitly approved.

## Tool integration

- Design tools/services for agent compatibility through standard interfaces
  (`cli-design` for CLI).
