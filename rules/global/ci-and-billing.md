# Quality tooling and CI

Procedures: code-quality-setup.

- Reuse repo/toolchain-required formatters or those useful for generated-output
  consistency/diff noise; no AI style/readability additions or formatting-only
  churn. Analyzers/lint only for correctness/architecture gaps missed by
  compiler/type checks/tests/review; prefer existing relevant rules. Markdown
  lint requires human-edited docs and real structural/rendering/readability
  need.
- Hooks only for evidenced recurring misses or risks better prevented pre-commit
  than existing checks; lightweight/staged-file scope. CI MUST NOT mutate repo.
  GitHub Actions push/pull_request jobs retain timeout-minutes: 10; optimize
  before user-approved extension, max 15. Longer checks manually. Stay within
  included usage unless paid spend approved; estimate monthly cost from
  billable time, frequency, runner rates for CI usage/cost audits or changes
  materially affecting billable usage.
- Scope CI to affected checks; include all potentially affected checks if
  uncertain. Preserve verification capability/required statuses. Reduce
  redundant work/time; require measured benefit.
- GitHub Actions JS actions: current GitHub GA Node major; documented migration
  opt-in, remove when obsolete. Fix runtime deprecation annotations in same
  change. No deprecated runtime-major pins in workflows/action metadata/setup
  actions unless user explicitly requests and documents risk.
- Mark jobs 未実行（課金制限） only with explicit payment-failure/spending-limit
  annotation, runner_id=0, zero steps. Waive commit/push/release blocking only
  after repo-standard local gates/applicable test/format/lint/build pass;
  record CI unrun/unverified. Missing/empty annotations, API/tool errors,
  timeouts, assigned runners, executed steps, unclear causes, test failures,
  failed/unrun local gates block.
- Find/run safe existing CLI/SDK/local alternatives for blocked steps; verify
  commit/artifacts/destination/live state; report unavailable steps. Keep
  verification/release/deploy/publish/auth/permission gates. Never change
  billing/workflow/branch-protection/runner settings or rerun just to retry
  billing; stop/report if branch protection requires check.
