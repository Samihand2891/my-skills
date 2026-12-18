# Decisions

## 2026-12-18 — Repository placement

- Publish the whole portable skill folder in the existing `my-skills` repository and list it in the root README. Keep the private Second Brain project and its vault out of this public skill repository.

## 2026-12-18 — Scope and provenance

- The user requested a **skill for a later build**, so this package prepares that build and does not execute the supplied document's setup mission now.
- Karpathy's primary gist supplies the persistent raw/wiki/schema architecture. The supplied document supplies Obsidian, private backup, setup and test details. Keep these provenances separate.
- The current Second Brain already has a taxonomy, disposable processed chunks, mastery state, dashboard, Obsidian vault and a nested Git repository. Its state must be reinspected at build time. Do not equate processed chunks with a persistent wiki or create another vault by default.
- Keep machine paths, personal CV information, and the existing vault's remote URL out of the publishable skill. The future builder discovers them from the approved local project.
- The public learning garden is separate from private notes. Require an explicit content allowlist for any future public output.
- Bundle light templates because the source mission explicitly calls for a project hub, decision note and source note. Avoid scripts because the requested behavior is a guided, tool-dependent setup rather than a deterministic repeated transform.
- Preserve the user-required ChangeLog.md, Decisions.md and Flow.md in the skill package. Publish only after review and a later push instruction.
