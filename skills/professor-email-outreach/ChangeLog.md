# Change log

## 2026-12-16 — Public repository package

- Published the skill under `skills/professor-email-outreach/` with a repository README and MIT license.
- Replaced the local PDF path and direct Notion page ID with portable discovery and access instructions.
- Clarified the description's request triggers for skill discovery.
- Kept the linter, references, tracker template, and maintenance documentation together.

## 2026-12-12 — Reading links for research directions

- Added verified paper links and reading notes for each suggested contribution. Separate reviewed papers from further reading and retain relevant links in requested proposals.

## 2026-12-12 — Review contributions before drafting

- Added a contribution review for every selected lab and a separate “build” instruction for drafting proposals.
- Applied the rule to full outreach packs and clarified how to handle individual labs, groups and later additions. Requested email drafting can continue during review.

## 2026-12-10 — Source-guide alignment

- Read the supplied 39-page Professor Email Guide and added references/source-guide.md with author attribution, source fingerprint, page map and explicit adaptation notes.
- Corrected the eight-block anatomy, subject formula, A–D lengths, seven /35 criteria, evidence ladder and 18-item checklist to follow the actual guide.
- Aligned templates, research-card/comparison factors, sample coaching notes, document guidance, Japan etiquette, indicative lead times and tracker terminology with cited pages.
- Preserved the user's existing Notion selection/priority workflow and action permissions. Historical policy examples remain conditional on current official verification.
- Updated linter budgets and added a review warning for subjects exceeding about 12 words. Added boundary tests for every template and subject length.
- Updated Decisions.md and Flow.md for source provenance and changed behavior.
- Validation passed: all 15 regression tests, bundled quick_validate.py, all 28 local Markdown links, 11 references, source fingerprint and package checks. The original PDF is not bundled; Notion was unchanged.

## 2026-12-10 — Initial completion, before the PDF was supplied

- Reworked SKILL.md around the existing Notion shortlist and reading map; removed automatic professor discovery, reranking, and tracker/calendar creation.
- Added all nine originally referenced Markdown resources, a Notion source/field map, an offline CSV header, and a standard-library email linter.
- Labeled templates, samples, budgets and the seven-criterion rubric as original replacements because the cited source guide was not supplied.
- Added Decisions.md and Flow.md to explain implementation choices and function/data flow.
- Added agents/openai.yaml UI metadata with normal automatic discovery retained.
- Verified 13 executable regression tests covering final-mode fields (including unclosed verification markers), Unicode names, subject/body handling, attachment warnings, UTF-8 BOM input, and CLI exit codes.
- Bundled quick_validate.py passed using PyYAML installed only in the chat's work/validation-deps directory; the linter itself has no third-party dependency.
- Package audit passed: all 25 local Markdown links resolve, all 10 references exist, the CSV has 16 unique columns, and UI metadata preserves automatic discovery. Notion inspection was read-only.
