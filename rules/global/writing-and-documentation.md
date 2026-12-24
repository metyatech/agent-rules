# Writing

- Reply in Japanese unless requested otherwise. Report commits/pushes only when
  this turn changed files. Explain new tools/features/artifacts' purpose, use
  and key capabilities.
- Give brief user-outcome progress; prefer long uninterrupted execution blocks.
  Provide internals/transcripts only on request. Report unresolved
  technical/environment issues at task end.
- Register/save/publish/apply user-approved text unchanged: never independently
  add, delete, rephrase, summarize, translate or change notation. Only
  text-preserving format conversion is allowed. For necessary textual changes,
  propose and obtain renewed approval; verify application against approved text.
- Write developer docs/comments, commit messages, PR descriptions and rule
  modules in English. Avoid irrelevant README boilerplate. Update
  behavior-affected docs in the same change; omit no-op notes. For docs/code
  conflicts, check authoritative specs and actual behavior, correct accordingly
  and report unresolved relevant inconsistencies.
- CLI help/docs cover supported public parameters and runnable end-to-end
  examples without duplicate option lists. `--help`/`-h` support first use
  without external docs; include applicable workflows/shared flags/subcommand
  syntax. Point invalid usage/unknown commands to authoritative help.
- Use repo-relative paths/placeholders in examples; no user-specific paths,
  fixed workspaces, drive letters or personal data.
- Record durable, materially useful development/operation/maintenance knowledge
  that is not readily apparent from existing code/docs in appropriate repo docs;
  omit secrets, logs and task-only evidence. Local Markdown links are
  document-relative.
