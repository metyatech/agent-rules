# Agent Runner Operations

- After any agent-runner change that requires a process or task restart to take
  effect, restart the affected local components before concluding.
- Verify and report each restarted component and final status using deterministic
  evidence such as a new PID, port check, or the latest task-run log showing the
  expected new behavior.
- For agent-runner behavior changes, identify the responsible runtime component
  before restarting.
