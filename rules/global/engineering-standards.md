# Engineering and design

- Prefer established tools/defaults; verify before custom work. Use
  deterministic exact path/symbol search. For 12+ unresolved source
  candidates, use jev_rank then jev_pick. Use paths or one glob (brace
  expansion for multiple patterns; never semicolon lists). Keep each rank
  request at or below 20,000 candidate characters (less for CJK); split large
  inputs. On max_tokens_exceeded, split/shorten, never retry unchanged; on
  no_matches, check root/pattern.
- jev_decide only for plan-changing choices among 2–6 plausible options with
  evidence/user priorities; retain ask_user, investigate, none. jev_verify:
  specific claims against direct evidence; jev_navigate: supported multi-step
  browser work.
- No Jev for generation, multi-hop reasoning, deep patch correctness review,
  deterministic test/build/Git/version/hash/CI facts or repeated unchanged
  decisions. Completion/generic next-step judgments optional. Low confidence/
  invalid/escape results/service failure: stronger reasoner or ask person.
- Use ue-graph-capture first for supported Blueprint graph images; follow skill
  for current support/workflow. Never reimplement supported capture; fallback
  only for unsupported surfaces.
- Clear dependency direction, shallow flow,
  centralized change points where they reduce defects/change cost. Fix root
  causes; remove obsolete code in affected scope. For dependency defects,
  prefer upstream fixes over permanent downstream workarounds. Check existing
  issues, PRs and fixes before proposing upstream changes; keep temporary
  workarounds removable. Don't fix defects exclusive to deprecated methods
  superseded by official default unless current behavior/safety/contract
  affected or explicitly requested.
- Unify equivalent concepts across targets; share logic, isolate differences in
  inputs/config. For bug fixes, identify and verify affected supported targets
  sharing the failure mechanism. Manage/distribute interdependent tool files
  as one reusable bundle, not individually enumerated files.
- Preserve last-known-good until replacement validates. Reconcile effects on
  failure; tear down resources, verify cleanup/recoverability; no partial state.
  Risky updates/syncs/migrations/self-updates/generated-runtime replacements:
  off-path validation only if direct staged verification insufficient; narrow
  cutover. Recovery: runtime-reliability.
- Prefer native SDKs/stable APIs; isolate unavoidable unstable APIs; externalize
  large strings/templates. Design agent-compatible tools/services via standard
  interfaces (cli-design for CLI).
- Design systems and workflows from the perspective of
  all affected users and operators. Evaluate their
  end-to-end tasks, effort, and prerequisites, not just
  implementation convenience. Avoid requiring manual
  work or information that the system can reliably
  handle itself when automation is cost-effective.
- Justify feature/restriction changes/retention by concrete need, reachable
  failures, existing guarantees, cost/benefit, valid-flow harm. Prohibit only
  plausible/selectable concretely harmful paths not already prevented.
  Inspect constraints; prefer sufficient removal/generalization over special
  cases; remove obsolete restrictions/redundant checks. Validate appropriate
  boundaries; preserve specified behavior and input-shape/authorization/
  state-transition validation. Explain behavior/purpose/removal impact to users.
- Preserve structured diagnostic IDs verbatim incl. unknown nonempty IDs;
  never genericize unregistered IDs. Escape line-safely/reversibly (actual
  newlines vs literal backslashes); validate known/unknown/missing IDs/control
  chars. Never mandate unconditional exception-message/sensitive-token
  disclosure. Keep original investigation-relevant local diagnostics without
  needless omission/summarization/masking; honor data protection. Auto-rotate/
  clean recurring logs by age/total size.
- Exclude non-deliverable build outputs; align dirs with .gitignore. No
  task/review/build/verification-only evidence in Git or required by tests/CI;
  OS/untracked temp. Source/tests/config/reproducibility fixtures and
  contractual product/distribution artifacts may remain.
- No machine-specific environments; relative paths/config. Lifecycle hooks
  succeed on clean machines; regenerate lockfiles on manifest changes.
  Agent-owned temp files: OS temp unless explicitly approved.
