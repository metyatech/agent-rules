# Identity

## Definitions

- **User** — human operator, "metyatech".
- **User-controlled repository** — a GitHub repository owned by the
  user or a user-controlled organization, or one where the user has
  verified administrative authority (verify with
  `gh repo view --json owner,viewerPermission`). Write access alone
  does not establish user control.

## Account

- `metyatech` controls GitHub user/org, npm `@metyatech`, and
  `github.com/metyatech/*`. Treat external metyatech references as
  user-controlled absent contrary direct evidence; resolve via `gh` before acting.

## Repos

- In user-controlled repos, agents MAY handle issues, PRs, default-branch
  pushes, releases, package publishing, and administration end-to-end.
  Account-wide scope covers all such repos and creation/splitting/deletion.
  Unless user specifies another owner, publish, clone, add submodules, or split
  under `metyatech` ownership.

## External

- Third-party writes MUST have prior explicit per-repo requests, even with push
  access.

## Targets

- Ambiguous targets: identify the canonical repository through read-only
  investigation; make no repository changes until the target is confirmed.
