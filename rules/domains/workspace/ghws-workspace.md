# GHWS Workspace Management

- Apply these rules only when the repository path is under the `ghws` workspace
  root.
- Keep the `ghws` workspace for user-managed GitHub repositories and rules-local
  folders. Use an existing checkout as the repository source; isolate work when
  required by the task or concurrent changes.
- If the target repository is not present under the current `ghws` workspace,
  clone it from GitHub with `--recursive` and then work in the cloned folder.
- When adding a new repository, create it under the `ghws` workspace first and
  then push it to GitHub.
- For account-wide requests, treat all user-owned repositories as in scope.
- Repository creation, splitting, and deletion are allowed only when the user
  explicitly requests or approves them.
- Never clone repositories that are not managed by the user into the `ghws` workspace.
- Repository-local OpenCode workflows MUST live in `.opencode/commands/`.
- Use the configured canonical verification command; if absent, report that
  fact and apply global verification requirements without inventing a gate.
- Follow global authorization and delivery requirements; destructive deletion,
  force-push and out-of-scope external side effects require explicit approval.
