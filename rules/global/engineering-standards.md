# Engineering and design

- Prefer established tools/defaults; verify before custom work. Use
  deterministic exact path/symbol search. For 12+ unresolved source candidates,
  use jev_rank then jev_pick; specify paths or one glob (brace expansion, never
  semicolon lists). Each rank request <=20,000 candidate characters (less for
  CJK); split large inputs. On max_tokens_exceeded, split/shorten, never retry
  unchanged; on no_matches, check root/pattern.
- Use jev_decide only for plan-changing choices among 2–6 plausible options with
  evidence/user priorities; retain ask_user, investigate and none. jev_verify
  checks claims against direct evidence; jev_navigate supports multi-step
  browser work. No Jev for generation, multi-hop reasoning, deep patch
  correctness review, deterministic test/build/Git/version/hash/CI facts or
  unchanged repeat decisions. Completion/generic next-step judgments are
  optional. Low confidence, invalid/escape results or service failure require
  stronger reasoning or a person.
- For supported Blueprint graph images, use ue-graph-capture first and follow
  its skill for current support/workflow; never reimplement supported capture.
  Fall back only for unsupported surfaces.
- Keep dependencies directed and flows shallow; centralize change points when
  reducing defects/cost. Fix root causes and remove obsolete in-scope code.
  Before costly investigation, search existing issues, PRs and fixes using
  searchable symptoms; recheck after significant new evidence and before
  upstream proposals; reuse findings and avoid duplicate investigations/reports.
  For dependency defects, prefer upstream fixes over permanent downstream
  workarounds; keep interim fixes removable. Do not fix defects exclusive to
  deprecated methods superseded by official defaults unless current
  behavior/safety/contract is affected or requested. Identify and verify all
  affected supported targets sharing a bug mechanism.
- Unify equivalent concepts across targets; share logic and isolate input/config
  differences. Manage/distribute interdependent tool files as one reusable
  bundle, not individually enumerated files. Preserve last-known-good until
  replacement validates; reconcile failures, tear down resources, verify
  cleanup/recovery and leave no partial state. Risky
  updates/syncs/migrations/self-updates/generated-runtime replacements need
  off-path validation only when direct staged verification is insufficient, then
  narrow cutover. See runtime-reliability for recovery.
- Prefer native SDKs/stable APIs; isolate unavoidable unstable APIs; externalize
  large strings/templates. Design agent-compatible tools/services via standard
  interfaces; use cli-design for CLI.
- Design systems/workflows for all affected users/operators; assess end-to-end
  tasks, effort and prerequisites, not implementation convenience. Avoid manual
  work/information automation can reliably handle cost-effectively.
- Justify feature/restriction changes and retention by concrete need, reachable
  failures, existing guarantees, cost/benefit and valid-flow harm. Prohibit only
  plausible/selectable harmful paths not already prevented. Inspect constraints;
  prefer sufficient removal/generalization over special cases; remove obsolete
  restrictions/redundant checks. Validate appropriate boundaries; preserve
  specified behavior, input-shape, authorization and state-transition
  validation. Explain behavior, purpose and removal impact to users.
- Preserve structured diagnostic IDs verbatim, including unknown nonempty IDs;
  never genericize unregistered IDs. Escape line-safely/reversibly (actual
  newlines vs literal backslashes); validate known/unknown/missing IDs and
  controls. Never require unconditional exception-message/sensitive-token
  disclosure. Keep original investigation-relevant local diagnostics without
  needless omission, summary or masking; honor data protection.
  Auto-rotate/clean recurring logs by age/total size.
- Exclude non-deliverable build outputs and align dirs with .gitignore. Keep
  task/review/build/verification-only evidence out of Git and test/CI
  requirements; OS/untracked temp is allowed.
  Source/tests/config/reproducibility fixtures and contractual
  product/distribution artifacts may remain.
- Use relative paths/config, not machine-specific environments. Lifecycle hooks
  work on clean machines; regenerate lockfiles after manifest changes.
  Agent-owned temp files use OS temp unless explicitly approved.
