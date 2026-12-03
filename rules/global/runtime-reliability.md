# Runtime reliability

## Runtime and async behavior

- Never block async APIs or use sync I/O where responsiveness is expected,
  nor rely on timing luck, partial staging, nondeterministic ordering or
  loosely bounded waits when deterministic design is available.
- Prefer push/event/signal synchronization; poll only without authoritative
  events, with justification, bounded cadence/retries. For retained workflows
  with safely resumable temporary usage limits, wait indefinitely with backoff;
  resume only on confirmed availability; never blindly replay uncertain outcomes.
- Retained async/queue/retry flows need explicit state, authoritative events,
  idempotent reconciliation, and stalled diagnostics as impact warrants.
  Investigate materially harmful intermittent failures; never dismiss required
  failures as flaky.
- Where continued operation warrants it, implement and verify automatic recovery.
  One-off probes may fail clearly and retry safely. Retained workflows default
  to no human stops unless continuing risks concrete harm and no feasible recovery;
  respect user-approved stops.
