# Resource lifecycle

- Diagnostics default read-only. Discovery/start never authorizes disposal.
  Disrupt pre-existing processes/shared services only when necessary in
  authorized scope with understood impact; out-of-scope/materially disruptive
  actions need explicit action-specific approval. Use official lifecycle for
  authorized stops/restarts; force termination after failed managed shutdown
  needs separate explicit approval.
- Clean agent-started isolated temp TEST fixtures without approval only with
  retained handle or verified executable identity and creation time. PID alone
  is insufficient; no broad process-name matches, unverified PIDs or
  process-tree kills for diagnostics. If ownership/identity is uncertain, leave
  running and report why.
- Autostart/scheduled/background processes: no console/GUI unless user
  interaction is required. Verify actual launch, not visibility settings;
  preserve startup/stop/monitoring/recovery/updates.
- Repo-scoped Git commands explicitly select repo regardless of cwd; avoid
  prompts. Omitted branch means current; direct main/master commits MAY be made
  in user-controlled repos.
- For Git/gh auth failures, distinguish credentials, permissions, helpers and
  process startup. In sandbox, do a read-only host auth check, then one approved
  same-operation host retry with repo/safety checks or stop/report. Never expose
  credentials.
- Before `git worktree add/move`, verify resolved canonical destination is an
  external sibling outside every existing Git working-tree root; otherwise stop.
- At completion, remove owned temp worktrees, local/remote task branches and
  temp/prompt files only after verifying ownership, unused/clean state (no
  uncommitted/unmerged work), applicable integration/commit/push, and no active
  worker/PR/process references. Use owning-tool cleanup; clean integrated
  resources awaiting its GC are not unfinished. Verify worktree directory and
  Git registration are gone. Unlink only verified task-owned node_modules
  junctions/symlinks, never targets; remove empty remnants. Preserve/report
  dirty, unmerged, shared, unowned, active or unexpected resources and why;
  current-task leftovers posing material risk block completion.

## Test isolation

- Tests/fixtures/mocks MUST NOT mutate real user data/config,
  credentials/tokens, browser profiles or auth/session files. Keep home/app-data
  defaults real until redirected. For stateful paths (missing-file defaults,
  fallbacks, login/retry callbacks), inject unique test-owned temp roots, use
  isolated fixtures and resolve/verify target containment BEFORE any write;
  mocked reads do not prevent production-default callback writes. Prefer
  injected paths/isolated subprocesses over shared home/config in concurrent
  tests; isolate before destructive tests. Regress original fallback writes;
  verify user state unchanged without exposing secrets/sensitive contents.
