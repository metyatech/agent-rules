# GUI design and verification

For new/major GUI designs and explicit GUI review, use `guided-gui-design`.

- Organize the primary flow around real user tasks, not the internal data
  model; group controls by task sequence and defer secondary detail. Use task
  language; keep domain terms only when part of users' work. For human/AI
  systems, do not expose operator/backend-only paths in product UI unless
  requested. Do not split beginner/expert modes unless requested.
- At each stage make context, target, next action, expected effect and result
  identifiable. Selection flows distinguish selection/source/target/result
  without tooltip or status-bar dependence. Give immediate, localized feedback
  for meaningful actions and consequential state changes; keep indications
  persistent where needed for subsequent decisions or recovery. Do not use
  persistent explanatory prose to compensate for unclear UI or require recall
  of hidden prior-screen state.
- Follow established control conventions; justify deviations by UX benefit
  versus surprise cost. Justify primary-flow horizontal scrolling; place
  primary confirmation near the artifact it commits.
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
- For new/major flows, layout changes or high-consequence paths, walk through
  the visible UI, review whole-screen screenshots at relevant viewport sizes
  (including reduced width where applicable), and check keyboard/focus.
  For isolated changes verify affected controls, flow or layout only.
  Iterate until the primary flow is immediately understandable.
