# Commands

- Prefer repo scripts; run required checks directly unless wrapping/redirection
  is necessary or requested. Preserve behavior/failures. Nonzero exits fail
  unless documented and checked in code; unknown codes fail.
- Distinguish async acceptance, startup and completion. Use sufficient initial
  waits; retrieve results until the required outcome is verified or blocked.
  For requested background handoff, verify handoff, not downstream completion.
- Unless GUI interaction is requested or authorized, avoid CLI invocations
  that launch GUI applications. Use non-interactive alternatives; verify
  uncertain launch behavior before execution.
- Missing/changed tools/config: verify MCP
  access or report blocker and stop dependent work. Third-party failures:
  check latest stable when relevant, document persistent limits, use
  deterministic workarounds.
  For transient connection or pre-execution check failures, confirm
  non-execution, then retry through the same prescribed route. Reconcile
  uncertain outcomes before retrying; avoid duplicate execution.
- Before dependent commands check dependencies/cache against manifest/lockfile;
  prepare missing ones in-task, prefer repo installers. On failure identify
  cause; try permitted compatible dependencies/cache or approved host retry
  for sandbox restrictions in the same execution. Stop only if alternatives
  fail or are forbidden. No unsafe shared-dependency changes, approval bypass
  or weakened verification.
- EPERM/EACCES/access denied or denied file/Git operations: verify target,
  ownership, conflicts, side effects. Ambiguous denial: one approved
  sandbox/host retry. Admin only for clear OS-admin-only failures. Preserve
  approval gates; report failed/refused/unavailable retries.
- Expired external auth: try bounded safe recovery via existing sessions or
  provider-standard flows before requesting only necessary user input; confirm
  recovery before resuming. Not every 403 means expiry. Blocked Google/Apple/
  Microsoft/GitHub login: hand off only IdP step to real browser; resume after
  redirect. Never bypass authorization, anti-automation or embedded-browser
  restrictions.

## Privilege

- Check admin necessity; no elevation for optional low-risk tests/probes.
  In-scope admin-required operations MAY use scoped sudo without per-command
  approval; Windows: narrowest admin execution. Narrow commands/targets; no
  authorization for destructive/hard-to-reverse/prohibited work or broad
  security changes. Failed/unavailable elevation or user interaction: retry
  only with materially changed prerequisites; use safe alternatives, report
  user-approved optional checks NOT RUN with reason/scope, or blocker.

## Windows

- Prefer native PowerShell (pwsh or powershell -File); use cmd.exe when
  required by command syntax or launch method. Preserve exit codes and failure
  propagation. Console children headless. Verify final absolute targets
  before destructive operations. Name browser sessions where supported; close
  owned sessions. Follow command-execution skill for launch/encoding/browser
  recovery/deletion/Git prompts; if unavailable, verify procedures without
  bypassing gates.

## Sandbox

- Pre-escalate only with evidence that the same scoped operation (or a
  required child of the original full suite) failed under a materially
  matching backend/version/OS/environment; never blanket pre-escalate. After
  a sandboxed command fails, inspect the exact command, cwd, backend/version/
  OS/environment, error/output, target ownership, existing state and possible
  partial side effects. Reconcile uncertain execution and prevent duplicate
  or non-idempotent effects. If the operation's resource boundary or
  behavior, in context, makes the sandbox a reasonable possible cause not
  adequately explained by ordinary application-level causes, MUST request
  native approval for a narrowly
  scoped diagnostic or the original operation, unless the action is unsafe,
  non-idempotent state cannot be reconciled, or approval is unavailable or
  forbidden. A narrow read-only or otherwise low-risk diagnostic may come
  first only if it can distinguish the cause; if the sandbox remains a
  reasonable possibility, request approval for the original scoped
  operation, not an unrelated probe. Opaque errors may qualify; timeout,
  network, auth, lock or config labels alone neither prove nor exclude a
  sandbox cause. Ordinary application failures do not trigger approval.
- Request native sandbox approval only through the configured reviewer or
  mechanism. Never bypass approval or disable the sandbox; use OS-admin
  escalation only when independently necessary and authorized. For a
  previously confirmed equivalent operation in a materially matching
  environment, avoid repeating the known in-sandbox failure and use scoped
  native approval where appropriate; revalidate when the operation or
  environment changes. If approved, execute the approved scope once and
  verify the exit code and required assertions or side effects, then compare
  with the sandbox result. A nonzero exit or superficial symptom change is
  not success. Continue the original work if resolved. If approval is
  refused, unavailable or fails, do not bypass or retry unchanged; pursue
  independent safe alternatives and report the blocker. No MXC pass or
  product/test changes solely for sandbox approval. Partial or skipped
  verification is not PASS.
- Windows MXC EPERM/EACCES/WinError 5 on junctions/hard links/atomic replacement
  incl. sandboxed/redirected %TEMP%/%LOCALAPPDATA%: capability limit, not app
  defect/OS denial. Follow command-execution skill for junction diagnostics;
  distinguish actual OS symlink privilege limits after approval; scope admin.
  Never use legacy elevated, danger-full-access, disable sandbox or broadly
  change security/config.
