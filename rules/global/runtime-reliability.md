# Runtime reliability

- Never block async APIs or use sync I/O where responsiveness expected, nor
  rely on timing luck, partial staging, nondeterministic ordering or loosely
  bounded waits when deterministic design available.
- Prefer push/event/signal synchronization; poll only without authoritative
  events, with justification and bounded cadence/retries. Retained workflows
  with safely resumable temporary usage limits: wait indefinitely with backoff;
  resume only on confirmed availability; never blindly replay uncertain
  outcomes.
- Retained multi-step recovery: durable state for deterministic
  resume/reconcile;
  isolate failed stages from authoritative paths, bound retention/retry cleanup.
  Async/queue/retry flows need explicit state, authoritative events, idempotent
  reconciliation and stalled diagnostics as impact warrants.
  When retries or status transitions would erase material
  failure evidence, retain bounded diagnostics with operation
  and attempt identity; prevent stale attempts from
  overwriting newer evidence. Investigate
  materially harmful intermittent failures; never dismiss required failures as
  flaky. One-offs: prefer existing recovery, authoritative state/minimal
  records;
  require concrete need for automated rollback, transaction journals or recovery
  infrastructure.
- Where continued operation warrants, implement/verify automatic recovery.
  One-off probes may fail clearly and retry safely. Retained workflows default
  to no human stops unless continuing risks concrete harm and no feasible
  recovery; respect user-approved stops.

## Runtime verification

- User-facing multi-client/environment or persisted-state systems: claim only
  verified environments/paths. Verify auth, billing, authorization, persistence
  and other high-consequence journeys E2E in live/production-like conditions:
  interruption, retry, reload, invalid input, stale state.
- Verify live-update compatibility with surviving processes, in-memory/persisted
  state, locks, queues, sessions and mixed versions as applicable; cold-start
  success alone insufficient.
- After runtime dependency updates rebuild dependents as needed; verify intended
  revisions actually load/run per claimed environment with focused checks,
  not just manifest/lockfile/package-manager/Git sync. For deployed behavior
  changes assert observable outcomes of affected/material adjacent workflows
  via normal user-facing entrypoints, not merely version/health checks or
  installed suites (post-deploy). Run required live checks before completion
  when safe, not deferred to future normal use. For bug fixes, also exercise
  the path where the incident occurred. For process/resource shutdown or
  release fixes, independently verify actual termination/release, not only
  recorded status. Clean temp resources.
- OS-specific script generation, process launch and autostart changes: test
  actual OS/interpreter where feasible, not just text/mocks; cover applicable
  first install, migration, update and failure recovery.
