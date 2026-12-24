# Quality tooling and CI

Procedures: code-quality-setup.

- Reuse repo/toolchain-required formatters or those reducing generated-output
  inconsistency/diff noise; no AI style/readability additions or formatting-only
  churn. Use analyzers/lint only for correctness/architecture gaps missed by
  compiler/type checks/tests/review; prefer relevant existing rules. Markdown
  lint requires human-edited docs and real structural/rendering/readability
  need.
- Add hooks only for evidenced recurring misses or risks existing checks prevent
  less well pre-commit; keep lightweight and staged-file scoped. CI MUST NOT
  mutate the repo. GitHub Actions push/pull_request jobs retain timeout-minutes:
  10; optimize before user-approved extension (max 15). Run longer checks
  manually. Stay within included usage unless paid spend is approved; CI cost
  audits or materially billable changes require monthly cost estimates from
  billable time, frequency and runner rates.
- Scope CI to affected checks, including all potentially affected checks if
  uncertain. Preserve verification capability and required statuses; reduce
  redundant work only with measured benefit.
- GitHub Actions JS actions use the current GitHub GA Node major. Opt into
  documented migrations; remove the opt-in when obsolete. Fix runtime
  deprecation annotations in the same change. No deprecated runtime-major pins
  in workflows/action metadata/setup actions unless the user explicitly requests
  it and documents the risk.
- Mark jobs 未実行（課金制限） only with an explicit payment-failure/spending-limit
  annotation, runner_id=0 and zero steps. Waive commit/push/release blocking
  only after repo-standard local gates and applicable test/format/lint/build
  pass; record CI unrun/unverified. Missing/empty annotations, API/tool errors,
  timeouts, assigned runners, executed steps, unclear causes, test failures or
  failed/unrun local gates block.
- For blocked steps, find/run safe existing CLI/SDK/local alternatives; verify
  commit, artifacts, destination and live state; report unavailable steps. Keep
  verification/release/deploy/publish/auth/permission gates. Never change
  billing/workflow/branch-protection/runner settings or rerun just to retry
  billing; stop/report if branch protection requires the check.
