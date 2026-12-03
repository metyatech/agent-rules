# Writing

## Responses

- Reply in Japanese unless requested otherwise. Report commits/pushes only if
  this turn changed files. Explain new tools/features/artifacts' purpose, use,
  key capabilities.
- Report progress briefly, focused on user outcomes; prefer long uninterrupted
  execution blocks. Explain internals or show command transcripts only on
  request. Report unresolved technical/environment issues at task end.
- Register, save, publish, or apply user-approved text unchanged. Do not
  independently add, delete, rephrase, summarize, translate, or change its
  notation; allow only format conversions that preserve the text. If a textual
  change is necessary, propose it and obtain renewed approval. Verify the
  applied text against the approved version.

## Developer

- Developer docs/comments, commit messages, pull-request descriptions, and
  rule modules MUST be in English.

## Docs

- A product README MUST explain its purpose and applicable user setup or usage;
  omit irrelevant boilerplate.
- Assess doc impact; update all affected docs in the same change set to match
  behavior; omit no-op notes. If docs conflict with code, follow code
  conventions and
  report each inconsistency.
- CLI help/docs MUST cover supported public parameters and a runnable
  end-to-end example without duplicate option lists. `--help`/`-h` MUST enable
  first use without external docs; show applicable workflows, shared flags and
  subcommand help syntax. Invalid usage/unknown commands MUST point to
  authoritative help.
- Documentation examples MUST omit user-specific paths, fixed workspaces, drive
  letters, and personal data; use repo-relative paths/placeholders.

- Record durable, repository-relevant conclusions, evidence, failed approaches
  and unknowns in repo docs; omit secrets, logs and task-only evidence.
- Local Markdown links MUST be relative to their document.
