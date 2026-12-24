# Quality tooling and CI

Procedures: code-quality-setup.

- Reuse repo/toolchain-required formatters or those improving generated-output
  consistency/diff noise; no AI style/readability additions or formatting-only
  churn. Analyzers/lint only for correctness/architecture gaps missed by
  compiler/type checks/tests/review; prefer existing relevant rules. Markdown
  lint: human-edited docs with real structural/rendering/readability need.
- Hooks: evidenced recurring misses or risks better prevented pre-commit than
  existing checks; lightweight/staged-file scope. CI MUST NOT mutate repo.
  GitHub Actions push/pull_request jobs: timeout-minutes: 10; optimize before
  user-approved extension (max 15). Longer checks manually. Stay within
  included usage unless paid spend approved; for CI usage/cost audits or
  material billable-usage changes, estimate monthly cost from billable time,
  frequency, runner rates.
- CI: affected checks (all potentially affected if uncertain); preserve
  verification capability/required statuses. Reduce redundant work/time with
  measured benefit.
- GitHub Actions JS actions: current GitHub GA Node major; documented migration
  opt-in, remove when obsolete. Fix runtime deprecation annotations in same
  change. No deprecated runtime-major pins in workflows/action metadata/setup
  actions unless explicitly user-requested with documented risk.
- Mark jobs 未実行（課金制限） only with explicit payment-failure/spending-limit
  annotation, runner_id=0, zero steps. Waive commit/push/release blocking only
  after repo-standard local gates/applicable test/format/lint/build pass;
  record CI unrun/unverified. Missing/empty annotations, API/tool errors,
  timeouts, assigned runners, executed steps, unclear causes, test failures,
  failed/unrun local gates block.
- Blocked steps: find/run safe existing CLI/SDK/local alternatives; verify
  commit/artifacts/destination/live state; report unavailable steps. Keep
  verification/release/deploy/publish/auth/permission gates. Never change
  billing/workflow/branch-protection/runner settings or rerun just to retry
  billing; stop/report if branch protection requires check.
