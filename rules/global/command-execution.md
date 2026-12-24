# Commands

- Prefer repo scripts; run required checks directly unless wrapping/redirection
  is necessary/requested. Preserve behavior/failure propagation: nonzero exits
  fail unless documented and checked in code; unknown exits always fail.
- Async: distinguish acceptance/startup/completion; wait sufficiently, then
  retrieve results until verified/blocked. Requested background handoff requires
  handoff verification only. Avoid CLI GUI launches unless requested/authorized;
  use noninteractive alternatives and verify uncertain launch behavior before
  execution.
- Missing/changed tools/config: verify MCP access; otherwise report blocker and
  stop dependent work. Third-party failures: check latest stable when relevant,
  document persistent limits and use deterministic workarounds. Transient
  connection/pre-execution failures: confirm non-execution before same-route
  retry; reconcile uncertain execution; prevent duplicate or non-idempotent
  effects.
- Before dependent commands, check dependencies/cache against manifest/lockfile;
  prepare missing ones in-task, preferring repo installers. On failure identify
  cause; try permitted compatible dependencies/cache or approved same-execution
  sandbox host retry. Never change shared dependencies unsafely. Never bypass
  approval or weaken verification. Stop only if alternatives fail/are forbidden.
- For denied file/Git operations or EPERM/EACCES/access denied, verify the
  explicit target, ownership, conflicts and side effects. Ambiguous denial
  requires one approved same-operation retry, subject to Sandbox prerequisites
  and exceptions; report failed/refused/unavailable retries. Elevate only for
  clear OS-admin-only failures.
- Expired external auth: try bounded safe recovery via existing
  sessions/provider-standard flows before requesting only necessary user input;
  confirm recovery before resuming. A 403 alone does not prove expiry. For
  blocked Google/Apple/Microsoft/GitHub login, hand off only the IdP step to a
  real browser; resume after redirect. Never bypass authorization,
  anti-automation or embedded-browser restrictions.

## Privilege

- Check admin need; no elevation for optional low-risk tests/probes. In-scope
  admin-required operations MAY use scoped sudo without per-command approval;
  Windows uses narrowest admin. Keep targets narrow; no authority for
  destructive, hard-to-reverse or prohibited work or broad security changes. If
  elevation fails/is unavailable or needs interaction, retry only after
  materially changing prerequisites; otherwise use safe alternatives or report
  user-approved optional checks NOT RUN with reason/scope, or blocker.

## Windows

- Prefer native PowerShell (pwsh or powershell -File); use cmd.exe only when
  syntax/launch requires it. Preserve exit/failure propagation; keep console
  children headless. Verify absolute destructive targets. Name/close owned
  browser sessions where supported. Follow command-execution skill for launch,
  encoding, browser recovery, deletion and Git prompts; if unavailable, verify
  without bypassing gates.

## Sandbox

- Pre-escalate only after the same scoped operation (or required child of the
  original full suite) failed under materially matching
  backend/version/OS/environment; never blanket. After failure inspect exact
  command, cwd, backend/version/OS/environment, error/output, target
  ownership/state and partial effects; reconcile uncertain execution. If context
  makes sandbox causation reasonably possible and ordinary application causes do
  not adequately explain it, MUST request configured native approval for a
  narrowly scoped diagnostic or original operation, except when unsafe,
  unreconcilable non-idempotent state, approval unavailable or action
  prohibited. Read-only/low-risk diagnostics may precede only if they
  distinguish causes; if sandbox remains plausible, seek approval for the
  original scoped operation, not an unrelated probe. Opaque errors may qualify;
  timeout/network/auth/lock/config alone neither prove nor rule out sandbox
  cause; ordinary application failures do not trigger approval.
- Never bypass approval or disable sandbox. OS-admin escalation needs
  independently necessary, authorized grounds. For an equivalent operation
  confirmed failed in a materially matching environment, do not repeat the
  in-sandbox failure; use scoped native approval where appropriate. Revalidate
  changed operation/environment. Once approved, execute that scope once; verify
  exit, required assertions/effects and comparison to sandbox results. Nonzero
  exit or superficial symptom change is not success. Continue original work if
  resolved. If retry/approval fails, is refused or unavailable, do not
  bypass/retry unchanged; use independent safe alternatives and report. No MXC
  pass or product/test changes solely for approval; partial/skipped verification
  is not PASS.
- Windows MXC EPERM/EACCES/WinError 5 on junctions, hard links or atomic
  replacement, including sandboxed/redirected `%TEMP%`/`%LOCALAPPDATA%`, is a
  capability limit, not an app defect/OS denial. Follow command-execution skill
  for junction diagnosis; after approval distinguish OS symlink privilege limits
  and scope admin. Never use legacy elevated, danger-full-access, disable
  sandbox or broadly change security/config.
