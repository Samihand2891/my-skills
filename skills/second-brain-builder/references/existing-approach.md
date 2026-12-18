# Existing Second Brain approach — observed snapshot

Observed in the user's local Second Brain project on 2026-12-18. Reinspect before building; paths, content and status can change. This reference describes the approach without embedding a machine-specific path, personal CV or remote URL in a publishable skill.

## Current shape

- The root is a file-based learning and interview-preparation system. `00_taxonomy/` holds hand-maintained skill, role and communication trees. Stable node IDs join role requirements to skills.
- `01_raw/` holds original learning/project material. `02_processed/` contains regenerable chunks and source-to-node mappings. `03_mastery/` has stateful mastery scores and role-gap results; `04_generated/` holds regenerable quizzes and questions.
- `dashboard.html` is a local static skill view. Its checklist is browser-local and distinct from demonstrated mastery. The displayed data has historically been seeded rather than fully generated from the live YAML/JSON; inspect the current version before claiming synchronization.
- `Obsidian Vault/` already contains topic notes, PDFs, ideas and daily notes. It has its own Git repository and remote, while the surrounding Second Brain root did not show a Git repository in this inspection. The parent is under a cloud-synchronized folder. Check the actual remote, visibility, ignore rules, tracked files and sync behavior before proposing another backup.
- `portfolio/learning-garden.html` and its design document are a public-facing prototype. The intended public flow uses an explicit allowlist of notes and metadata. The private vault, raw sources, mastery state and resumes must not become a public build input. Browser-local course progress is a demo state, not shared progress.

## Consequence for a Karpathy-inspired build

This project already has valuable raw, processed and state layers, but `02_processed/` is disposable and is not the persistent, linked synthesis wiki in Karpathy's pattern. Propose the smallest persistent wiki addition that works with the existing Obsidian vault and root instructions. Decide its location with the user after inspecting live links and repositories; do not rename taxonomy nodes, merge mastery with checklist state, duplicate the vault, or assume the nested Git remote is a private backup.

The current project instructions contain more specific rules for its files. Follow them when later editing that project, while treating this snapshot only as orientation.
