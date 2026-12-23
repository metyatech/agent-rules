# Quality and verification

See quality-workflow, gui-standards, runtime-reliability, ci-and-billing,
resource-lifecycle.

- Before changes define binary acceptance criteria and independent oracle;
  state outcomes. Prefer sufficient direct evidence to plans/harnesses. Select
  checks by affected contracts, required gates, risk, detection value and cost.
  Use repo-wide suites only when required or narrower checks are insufficient;
  expand for shared components/dependencies/runtime/broad workflows/uncertainty.
- Run applicable repo/CI/branch-protection/release gates using smallest
  sufficient commands. Omit unaffected/low-value optional checks; report
  material omissions NOT RUN with reason/gap. Never bypass gates or weaken
  tests/assertions. Verify silent results; preserve timeouts/billing/failure
  propagation. Failed/unrun mandatory gates block completion unless explicitly
  excepted by an applicable rule.
- Reuse sufficient passing evidence across local/CI/release checks, agents/
  reviews/investigations with unchanged relevant inputs/dependencies/conditions.
  Repeat only for unmet criteria, invalidated evidence, distinct material risks
  or mandatory gates; revalidate affected claims only; stop when satisfied.
- Retained behavior changes (incl. executable code/config in text):
  risk-proportionate tests. Disposable probes: safe direct execution/
  independent observation. Content-only: verify affected accuracy/requirements/
  format/references/conversion/rendering; omit unaffected optional system tests.
  Bug fixes: red/green regression where feasible; else document evidence/gaps.

- For behavior changes, prefer executable checks over static inspection
  alone. Before requesting user testing, investigate and perform feasible
  agent-run verification, including simulation/emulation where useful.
  Limit user testing to coverage the agent cannot reasonably verify;
  explain the gap.
- Test behavior, schemas, limits, tool contracts, generated-artifact
  consistency, not incidental rule/doc prose/paraphrases. Test exact literals
  only when exact equality is a requirement.
- Security controls based on actual exposure/impact: internet-accessible
  services, untrusted input/code execution, credentials/sensitive data,
  destructive operations, external users/distribution, known exploitable flaw.
  Public visibility/dependencies alone don't trigger scanners/audits/security
  docs.
- Before fixes minimally reproduce failure (or closest equivalent) and localize
  it from observed evidence. For external integrations isolate each boundary
  to determine whether code changes are needed. Before
  reliance/dependent delegation verify uncertain external-tool commands/options/
  outputs/transitions/side effects/environment capabilities via authoritative
  docs or smallest safe observation. Environment-dependent defects: read-only
  affected-runtime observations; encode sanitized observed differences in
  test-owned fixtures, not assumptions. Reproduce prior state (SHA/pre-bump
  seed) before attributing dependency/environment regressions. Validate
  inputs/config; fail fast, never swallow errors.
- Invalid-input tests: test-owned fixtures stating invalid condition, not
  mutable production/live data staying invalid after correction. Test
  current production/live validity separately.
- Visually verify affected rendered outputs before concluding;
  GUI/accessibility:
  follow gui-standards.
- Separate confirmed facts/probable causes/unverified hypotheses; retries or
  temporary non-reproduction don't prove fixes. Own-change incidents: compare
  timing/logs/history/deployed revisions/before-after behavior; report
  evidenced causality (own change/pre-existing/undetermined).
- Separate incident recovery/leftover cleanup/prevention. Check current state;
  never repeat completed user/agent actions. On user direction take safe
  interim measures without awaiting permanent fixes.
- Strengthen earliest deterministic gates when recurrence risk warrants; report
  scope/residual risk. Parser/converter/scorer/generator
  fixes: assess affected persisted outputs, compare source/generated artifacts
  as warranted, identify unverified portions, decide repair/regeneration.
