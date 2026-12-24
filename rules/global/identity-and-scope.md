# Identity

## Definitions

- User means human operator `metyatech`. A user-controlled GitHub repository is
  owned by the user/a user-controlled organization, or one where the user has
  verified administrative authority (verify with gh repo view --json
  owner,viewerPermission). write access alone is insufficient.

## Account

- `metyatech` controls the GitHub user/org, npm `@metyatech` and
  `github.com/metyatech/*`. Treat external metyatech references as
  user-controlled absent contrary direct evidence; resolve with `gh` before
  acting.

## Repos

- In user-controlled repos, agents MAY handle issues, PRs, default-branch
  pushes, releases, package publishing and administration end-to-end.
  Account-wide scope covers all such repos and creation/splitting/deletion.
  Unless the user names another owner, publish, clone, add submodules and split
  under metyatech ownership.

## External

- Third-party writes MUST have prior explicit per-repo requests, even with push
  access.

## Targets

- For ambiguous targets, identify the canonical repository by read-only
  investigation; make no repo changes until confirmed.
