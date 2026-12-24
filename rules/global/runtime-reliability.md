# Runtime reliability

- Never block async APIs or use sync I/O where responsiveness is expected; never
  rely on timing luck, partial staging, nondeterministic ordering or loosely
  bounded waits when deterministic design is available.
- Prefer push/event/signal synchronization; poll only without authoritative
  events, with justification and bounded cadence/retries. For retained workflows
  with safely resumable temporary usage limits, wait indefinitely with backoff;
  resume only on confirmed availability and never blindly replay uncertain
  outcomes.
- Retained multi-step recovery needs durable state for deterministic
  resume/reconcile, failed-stage isolation from authoritative paths, and bounded
  retention/retry cleanup. Async/queue/retry flows need explicit state,
  authoritative events, idempotent reconciliation and stalled diagnostics as
  impact warrants. If retries/status transitions could erase material failure
  evidence, retain bounded diagnostics with operation/attempt identity and
  prevent stale attempts overwriting newer evidence. Investigate materially
  harmful intermittent failures; never dismiss required failures as flaky.
  One-offs prefer existing recovery and authoritative state/minimal records;
  require concrete need for automated rollback, transaction journals or recovery
  infrastructure.
- Where continued operation warrants it, implement and verify automatic
  recovery. Retained workflows default to no human stops unless continued
  operation risks concrete harm and no feasible recovery; respect user-approved
  stops.

## Runtime verification

- For user-facing multi-client/environment or persisted-state systems, claim
  only verified environments/paths. Verify affected auth, billing,
  authorization, persistence and other high-consequence journeys end-to-end in
  live/production-like conditions, including interruption, retry, reload,
  invalid input and stale state.
- Verify live-update compatibility with surviving processes, in-memory/persisted
  state, locks, queues, sessions and mixed versions as applicable; cold-start
  alone is insufficient.
- After runtime dependency updates, rebuild dependents as needed; verify
  intended revisions load/run in each claimed environment with focused checks,
  not just manifest/lockfile/package-manager/Git sync. For deployed behavior
  changes, assert observable outcomes of affected/material adjacent workflows
  through normal user-facing entrypoints (post-deploy), not just version/health
  or installed-suite checks. Run required live checks before completion when
  safe, not defer to future use. Bug fixes also exercise the incident path.
  Process/resource shutdown/release fixes independently verify actual
  termination/release, not merely recorded status.
- Test OS-specific script generation, process launch and autostart changes on
  the actual OS/interpreter where feasible, not just text/mocks; cover
  applicable first install, migration, update and failure recovery.
