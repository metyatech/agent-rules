# Release and publication

## Packaging hygiene

- Every published artifact MUST include a LICENSE file. For copyright holder,
  author and publisher metadata, use explicitly designated identity or existing
  project metadata; otherwise effective Git `user.name`.
- Exclude non-deliverable build/test outputs and local config from published
  artifacts; verify each against its delivery contract.
- For versioned releases, document versioning policy and breaking changes; align
  release version with its Git tag.

## Trusted publishing

- Public npm packages published from GitHub Actions MUST use npm trusted
  publishing (OIDC) instead of long-lived tokens whenever supported by the
  registry; the workflow MUST use qualifying Node and npm versions.

## GitHub repository metadata

- Set public-repo Description/Topics when materially useful for identification,
  discovery or management; set Homepage only to a real useful destination.
  Topics MUST be relevant, stable, lowercase GitHub topics describing language,
  platform, domain and artifact type.

## Verification of published artifacts

- When package publication/update is in scope, complete required
  destination-contract publication steps; verify clean installation, correct
  resolution and execution via documented setup.

## New repository bootstrap

- When intentionally isolating work in a new user-owned canonical repository,
  bootstrap a real Git repo, create its GitHub remote and push initial history
  before reporting completion. Skip only on explicit user opt-out.
