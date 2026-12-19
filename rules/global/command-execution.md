# Commands

- Prefer repo scripts; run required checks directly unless wrapping/redirection
  is necessary or requested. Preserve behavior/failures. Nonzero exits fail
  unless documented and checked in code; unknown codes fail.
- Distinguish async acceptance, startup and completion. Use sufficient initial
  waits; retrieve results until the required outcome is verified or blocked.
  For requested background handoff, verify handoff, not downstream completion.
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

- Pre-escalate only with evidence of same scoped operation or
  required child of original full suite failing under same backend/version/
  OS/environment. Auth/network/timeout/lock/config errors alone aren't MXC or
  OS permission signatures. No blanket escalation.
- New MXC signature: native approval, not sudo, once for same command/cwd
  (original full suite, not link probe), configured reviewer (auto_review
  if available). Brief reason per request. If approved run once; verify
  exit/all assertions. Equivalent host success suffices; no MXC pass or
  product/test changes solely for MXC. Partial/skipped isn't PASS.
  Refused/unavailable/failing: no bypass or unchanged retry.
  Reassess the original reason after material changes to the
  operation or conditions; obtain fresh approval where required.
  Report gaps; continue independent work.
- Windows MXC EPERM/EACCES/WinError 5 on junctions/hard links/atomic replacement
  incl. sandboxed/redirected %TEMP%/%LOCALAPPDATA%: capability limit, not app
  defect/OS denial. Follow command-execution skill for junction diagnostics;
  distinguish actual OS symlink privilege limits after approval; scope admin.
  Never use legacy elevated, danger-full-access, disable sandbox or broadly
  change security/config.
