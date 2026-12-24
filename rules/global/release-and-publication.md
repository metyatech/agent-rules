# Release and publication

## Packaging hygiene

- Every published artifact MUST include LICENSE. Copyright
  holder/author/publisher metadata: explicitly designated identity or
  existing project metadata, else effective Git user.name.
- Exclude non-deliverable build/test outputs and local config.
  Verify published artifacts against their delivery contract.
- Versioned releases: document versioning policy and breaking changes;
  align release version with Git tag.

## Trusted publishing

- Public npm packages published via GitHub Actions: use npm trusted
  publishing (OIDC), not long-lived npm tokens, whenever the registry
  supports it. Publish workflow MUST use compatible Node/npm versions.

## GitHub repository metadata

- Set public-repo Description/Topics when they materially aid identification,
  discovery, or management; set Homepage only for a real, useful destination.
- Topics MUST be relevant, stable, lowercase GitHub topics that describe the
  repository's language, platform, domain, and artifact type.

## Verification of published artifacts

- In-scope package publication/update: complete required publication steps
  per destination delivery contract; verify clean installation, correct
  resolution and execution via documented setup.

## New repository bootstrap

- When intentionally isolating work in a new user-owned canonical
  repository, initialize Git, create GitHub remote and push initial history
  before completion unless user explicitly opts out.
