# Quality and verification

See quality-workflow, gui-standards, runtime-reliability, ci-and-billing,
resource-lifecycle.

- Before changes, set binary acceptance criteria and an independent oracle;
  state outcomes. Prefer sufficient direct evidence to plans/harnesses. Select
  checks by affected contracts, required gates, risk, detection value and cost.
  Use repo-wide suites only when required/narrower checks are insufficient;
  expand for shared components/dependencies/runtime/broad workflows/uncertainty.
- Run applicable repo/CI/branch-protection/release gates with the smallest
  sufficient commands. Omit unaffected/low-value optional checks; report
  material omissions NOT RUN with reason/gap. Never bypass approval or
  applicable gates or weaken tests/assertions/verification. Verify silent
  results; preserve timeouts, billing and failure propagation. Failed/unrun
  mandatory gates block unless an applicable rule explicitly excepts them.
- Reuse sufficient passing local/CI/release, agent, review and investigation
  evidence when relevant inputs/dependencies/conditions are unchanged. Repeat
  only for unmet criteria, invalidated evidence, distinct material risks or
  mandatory gates; revalidate affected claims only; stop when satisfied.
- Retained behavior changes (including executable code/config in text) need
  risk-proportionate tests. Disposable probes: safe direct execution and
  independent observation. Content-only: verify affected accuracy, requirements,
  format, references, conversion and rendering; omit unaffected optional system
  tests. Bug fixes: red/green regression where feasible; otherwise document
  evidence/gaps.
- For behavior changes, prefer executable checks over static inspection alone.
  Before user testing, investigate and perform feasible agent-run verification,
  including simulation/emulation where useful. Limit user testing to coverage
  the agent cannot reasonably verify; explain the gap.
- Test behavior, schemas, limits, tool contracts and generated-artifact
  consistency, not incidental rule/doc prose or paraphrases. Test exact literals
  only where exact equality is required.
- Base security controls on actual exposure/impact: internet-accessible
  services, untrusted input/code execution, credentials/sensitive data,
  destructive operations, external users/distribution or known exploitable
  flaws. Public visibility/dependencies alone do not trigger
  scanners/audits/security docs.
- Before fixes, minimally reproduce failure or closest equivalent and localize
  from evidence. For external integrations, isolate each boundary to determine
  whether code changes are needed. Before relying on/delegating uncertain
  external-tool commands/options/outputs/transitions/side effects/capabilities,
  verify via authoritative docs or smallest safe observation. For
  environment-dependent defects, use read-only affected-runtime observations and
  sanitized observed differences in test-owned fixtures, not assumptions.
  Reproduce prior state (SHA/pre-bump seed) before attributing
  dependency/environment regressions. Validate inputs/config; fail fast, never
  swallow errors.
- Invalid-input tests use test-owned fixtures stating the invalid condition, not
  mutable production/live data left invalid after correction; test current
  production/live validity separately.
- Visually verify affected rendered outputs before concluding; GUI/accessibility
  follows gui-standards.
- Separate confirmed facts, probable causes and unverified hypotheses. Retries
  or temporary non-reproduction do not prove fixes. For own-change incidents
  compare timing/logs/history/deployed revisions/before-after behavior and
  report evidenced causality (own change/pre-existing/undetermined).
- Separate incident recovery, leftover cleanup and prevention. Check current
  state; never repeat completed actions. On user direction, take safe interim
  measures without awaiting permanent fixes.
- Strengthen earliest deterministic gates when recurrence risk warrants; report
  scope/residual risk. For parser/converter/scorer/generator fixes, assess
  affected persisted outputs, compare source/generated artifacts as warranted,
  identify unverified portions and decide repair/regeneration.
