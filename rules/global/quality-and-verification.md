# Quality and verification

GUI verification: `gui-standards`. Procedural detail: `quality-workflow`.

## Verification gates

- Define outcome, binary acceptance criteria, and an independent oracle.
  Choose normal/boundary/failure and broader integration/E2E/repo-wide
  checks by affected contracts, risk, detection value, total cost—not change
  size. Expand when shared components, dependencies, runtime, broad workflows, or
  uncertainty warrant. Prefer direct checks; make one-off tools only when simpler
  checks cannot supply necessary evidence cost-effectively. Reassess when blocked.
  Simple probes/text edits need no bespoke harness when direct observation
  suffices.
- Run applicable repo/CI/branch-protection/release gates with smallest sufficient
  commands: focused investigation, full final set. Omit unaffected/
  low-value optional checks autonomously; report material omissions NOT RUN with
  reason/residual gap, never PASS. Never bypass enforced gates, skip mandatory
  checks, or weaken tests/assertions. Verify silent results; preserve
  timeouts, billing, failure propagation. Failures/missing mandatory gates block.
- Reuse sufficient evidence across checks/agents under unchanged
  inputs/dependencies/conditions. Before extra checks, identify unmet criteria
  or distinct uncovered risks; stop when acceptance criteria and
  applicable gates are met.
- Retained behavior changes, including executable code/config in text files,
  need risk-proportionate tests. Disposable probes may use safe direct execution/
  independent observation. Content-only edits: verify affected accuracy,
  requirements, format, references, conversion, rendering; omit unaffected
  optional system tests. Bug fixes MUST add red/green regression tests when
  feasible; otherwise document alternative evidence/gaps.
- Test behavior, schemas, limits, tool contracts, generated-artifact consistency,
  not rule/docs wording/paraphrases (duplicate policy, break equivalent rewrites).
  Exact literals require concrete external machine-identifier/protocol mandates.
- Choose security controls for actual exposure (internet-accessible service,
  untrusted input/code execution, credentials/sensitive data, destructive
  operations, external users/distribution, known exploitable flaw); assess impact.
  Public visibility or dependencies alone do not trigger scanners, audits, or
  security documents.
- Reproduce minimally. For environment-dependent defects, observe affected
  runtimes read-only, encode relevant sanitized differences in test-owned
  fixtures, not assumptions. Reproduce prior state (SHA/pre-bump seed) before
  attributing dependency/environment regressions. Validate inputs/config, fail
  fast, never swallow errors.

## Negative-test fixtures

- Invalid-input tests MUST use test-owned fixtures stating the invalid condition,
  never rely on mutable production/live data remaining invalid after correction.
  Test current production/live data validity separately.

## GitHub Actions billing blocks

- Mark jobs `未実行（課金制限）` only with explicit payment-failure/spending-limit
  annotation, `runner_id=0`, zero steps. Waive commit/push/release blocking only
  if repo-standard local gates and applicable test/format/lint/build pass; record
  CI unrun/unverified. Missing/empty annotations, API/tool errors, timeouts,
  assigned runners, executed steps, unclear causes, test failures, failed/unrun
  local gates block.
- Find/run safe existing CLI/SDK/local alternatives for blocked steps; verify
  commit, artifacts, destination, live state; report unavailable steps.
- Keep all verification/release/deploy/publish/authentication/permission gates.
  Never change billing/workflow/branch-protection/runner settings or rerun just
  to retry billing. Stop/report if branch protection requires the check.

## Runtime verification

- For user-facing multi-client/environment or persisted-state systems, claim
  only verified environments/paths. Verify authentication, billing, authorization,
  persistence, other high-consequence journeys E2E in live/production-like
  conditions: interruption, retry, reload, invalid input, stale state.
- Verify live-update compatibility with surviving processes, in-memory/persisted
  state, locks, queues, sessions, and mixed versions as applicable; cold-start
  success alone is insufficient.
- After runtime dependency updates, rebuild dependent artifacts as needed and
  verify intended revisions actually load/run per claimed environment with
  focused checks; manifest/lockfile/package-manager/Git sync alone is
  insufficient. For deployed behavior changes, assert observable outcomes of
  affected and material adjacent workflows via normal user-facing entrypoints,
  not merely version/health checks or installed suites (`post-deploy`). Clean
  temp resources.
- Test OS-specific script generation, process launch, and autostart changes on
  actual OS/interpreter where feasible, not just text/mocks; cover applicable
  first install, migration, update, and failure recovery.

## Bug handling

- Separate confirmed facts, probable causes, unverified hypotheses; retries or
  temporary non-reproduction alone don't prove fixes.
- For incidents following own changes, compare timing, logs, history, deployed
  revisions, before/after behavior; report evidenced causality (own change,
  pre-existing, or undetermined).
- Separate incident recovery, leftover cleanup, prevention. Check current state
  before recovery; never repeat completed user/agent actions. On user direction,
  take safe interim measures without awaiting permanent fixes.
- Strengthen earliest deterministic gates when recurrence risk warrants; report
  scope/residual risk; never claim bug-free.
- For parser/converter/scorer/generator fixes, assess affected persisted outputs,
  compare source/generated artifacts as warranted, identify unverified portions,
  decide repair/regeneration.
