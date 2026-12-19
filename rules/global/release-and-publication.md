# Release and publication

## Packaging hygiene

- Every published artifact MUST include a LICENSE file.
  For copyright holder, author, and publisher metadata, use the
  explicitly designated identity or existing project metadata;
  otherwise use the effective Git `user.name`.
- Exclude non-deliverable build/test outputs and local config.
  Verify published artifacts against their delivery contract.
- For versioned releases, document the versioning policy and breaking changes;
  align the release version with its Git tag.

## Trusted publishing

- For public npm packages published from GitHub Actions, use
  npm trusted publishing (OIDC) instead of long-lived npm
  tokens whenever the package's npm registry supports it. The
  publish workflow MUST run on a Node and npm runtime version
  that satisfies trusted-publishing requirements.

## GitHub repository metadata

- Set public-repo Description/Topics when they materially aid identification,
  discovery, or management; set Homepage only for a real, useful destination.
- Topics MUST be relevant, stable, lowercase GitHub topics that describe the
  repository's language, platform, domain, and artifact type.

## Verification of published artifacts

- When package publication or update is in scope, complete the required
  publication steps under the destination delivery contract; verify clean
  installation, correct resolution and execution of the published package
  via documented setup.

## New repository bootstrap

- When work is intentionally isolated into a new user-owned
  repository because that repository is the canonical home for
  the work, bootstrap it as a real Git repository, create the
  GitHub remote, and push the initial history before reporting
  completion. Skip this only when the user explicitly opts out.
