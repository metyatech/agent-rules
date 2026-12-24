# GUI design and verification

For new/major GUI designs and explicit GUI review, use `guided-gui-design`.

- Organize primary flow by real user tasks, not internal data model; group
  controls by task sequence, defer secondary detail. Use task language;
  domain terms only if part of users' work. Human/AI systems: no
  operator/backend-only product UI paths unless requested. No
  beginner/expert modes unless requested.
- At each stage make context, target, next action, expected effect and result
  identifiable. Selection flows distinguish selection/source/target/result
  without tooltip or status-bar dependence. Give immediate, localized feedback
  for meaningful actions and consequential state changes; keep indications
  persistent where needed for subsequent decisions or recovery. Do not use
  persistent explanatory prose to compensate for unclear UI or require recall
  of hidden prior-screen state.
- Justify control-convention deviations by UX benefit vs surprise cost;
  justify primary-flow horizontal scrolling. Place primary confirmation
  near committed artifact.
- Distinguish destructive/irreversible actions and make them confirmable or
  undoable. Prevent invalid states at input boundaries where possible; show
  validation next to the offending control. Provide visible recovery where
  mistakes are plausible. Preserve costly Web GUI drafts across reloads and
  accidental closes, or provide equally safe recovery; never silently discard.
- Personal UI: accessible names, visible focus, primary-flow keyboard access
  and non-color cues where relevant; no default full WCAG conformance, scans
  or new accessibility harness. External-user UI or explicit accessibility
  requirements: meet WCAG 2.1 AA contrast (4.5:1 text, 3:1 large text/UI)
  and other applicable targets; retain visible focus or equivalent.
- New/major flows, layout changes or high-consequence paths: walk visible
  UI, review whole-screen screenshots at relevant viewport sizes (incl.
  reduced width where applicable), check keyboard/focus. Isolated changes:
  verify affected controls/flow/layout only.
