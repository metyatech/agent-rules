# Writing

- Reply in Japanese unless requested otherwise. Report commits/pushes only
  when this turn changed files. Explain new tools/features/artifacts' purpose,
  use, key capabilities.
- Brief user-outcome progress; prefer long uninterrupted execution blocks.
  Internals/command transcripts only on request. Report unresolved technical/
  environment issues at task end.
- Register/save/publish/apply user-approved text unchanged. Never independently
  add/delete/rephrase/summarize/translate/change notation; only text-preserving
  format conversions. For necessary textual changes propose and obtain renewed
  approval. Verify applied against approved text.
- Developer docs/comments, commit messages, PR descriptions and rule modules:
  English.
- No irrelevant README boilerplate. Update all affected docs with behavior in
  same change set; omit no-op notes. Docs/code conflict: check authoritative
  specifications and actual behavior to determine what to correct; report
  unresolved task-relevant inconsistencies.
- CLI help/docs: supported public parameters, runnable end-to-end example,
  no duplicate option lists. --help/-h enable first use without external docs;
  applicable workflows/shared flags/subcommand help syntax. Invalid usage or
  unknown commands point to authoritative help.
- Documentation examples: repo-relative paths/placeholders; no user-specific
  paths, fixed workspaces, drive letters or personal data.
- Record durable knowledge materially useful for future development, operation
  or maintenance and not readily apparent from existing code or docs in
  appropriate repo docs; omit secrets, logs and task-only evidence. Local
  Markdown links document-relative.
