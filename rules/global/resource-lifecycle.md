# Resource lifecycle

- Diagnostics default read-only. Disrupt pre-existing processes/shared services
  only when necessary within authorized scope and impact is understood. Obtain
  explicit action-specific approval for out-of-scope or materially disruptive
  actions. Discovery/start does not authorize disposal. Use official lifecycle
  for authorized stops/restarts; separate explicit force-termination approval
  after managed shutdown fails.
- Clean agent-started isolated temp test fixtures without approval only with
  retained handle or verified executable identity and creation time. PID alone
  insufficient; no broad process-name matches, unverified PIDs or process-tree
  kills for diagnostics. Uncertain ownership/identity: leave running, report
  why.
- Autostart/scheduled/background processes: no console/GUI unless user
  interaction required. Verify actual launch, not visibility settings; preserve
  startup/stop/monitoring/recovery/updates.
- Repo-scoped Git commands explicitly select repo regardless of cwd; avoid
  prompts. Omitted branch means current; direct main/master commits MAY be made
  in user-controlled repos.
- Git/gh auth failures: distinguish credentials, permissions, helpers, process
  startup. Sandbox: read-only host auth check, then one approved same-operation
  host retry with repo/safety checks or stop/report. No credential exposure.
- Before git worktree add/move verify resolved canonical destination is an
  external sibling outside all existing Git working-tree roots; otherwise stop.
- At completion remove owned temp worktrees, local/remote task branches and
  temp/prompt files only after verifying ownership, unused/clean state (no
  uncommitted/unmerged work), applicable integration/commit/push, no active
  worker/PR/process references. Use the owning tool for managed cleanup;
  clean integrated resources awaiting its GC are not unfinished. Verify removed
  worktree directory and Git registration gone. Unlink only verified task-owned
  node_modules junctions/symlinks, never targets; remove empty remnants.
  Preserve/report dirty/unmerged/shared/unowned/active/unexpected resources
  and why; leftovers caused by the current task block completion when they
  pose material risk.

## Test isolation

- Tests/fixtures/mocks never mutate real user data/config, credentials/tokens,
  browser profiles or auth/session files. Home/app-data defaults remain real
  until redirected. Inject unique test-owned temp roots for stateful paths
  (missing-file defaults, fallbacks, login/retry callbacks); verify resolved
  target containment BEFORE any test write. Mocked reads don't prevent
  production-default callback writes. Prefer injected paths/isolated
  subprocesses
  over shared home/config changes in concurrent tests; isolate before
  destructive
  tests. Regress original fallback writes; verify unchanged user state without
  exposing secrets/sensitive contents.
