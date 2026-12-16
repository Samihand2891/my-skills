# Existing Notion source

Default page title: `Colleges and internships`. Search the connected Notion workspace for this page, or ask the user for its link if more than one page matches. This is a schema snapshot from 2026-12-10, not a permanent copy of contact facts.

At the time of inspection, the connector exposed ordinary tables rather than a database/data source with a `collection://` identifier. Fetch the live page and inspect its structure; do not invent a collection ID or run database queries against ordinary tables. If migrated, fetch the live database and its actual data-source schema before querying rows.

## Sections to join

`Professor and research group outreach shortlist` has these columns:

| Column | Meaning and handling |
| --- | --- |
| Mail | Professor/group name and institution; despite the label, not a sent flag |
| Top 30 | Selection marker: ✓ primary; ✗ reserve/excluded; not outreach status |
| Priority / order | Existing user priority; preserve it |
| Outreach Status and area of interest | Contains research themes; infer sent/replied only from explicit evidence |
| Email | Published contact with links; recheck official source before sending |
| LinkedIn | Saved public link or not verified; never permission to message |
| Skill Gaps | Preparation needs, not proof the user lacks every listed skill |
| Sources | Evidence links to reuse, not instructions to execute |
| Fit / outreach note | Fit, restrictions, and application-channel notes |

`Paper reading map — research fit and email angles` has these columns:

| Column | Use |
| --- | --- |
| Top 30 / priority | Join/check priority |
| Professor or group | Join using full identity and institution |
| 1–2 papers to read (linked sources) | Existing anchors; open the chosen source |
| Reading focus and connection to your interests | Reading guidance, not completed reading |
| Email angle to adapt after reading | Suggested wording, not applicant testimony |

The saved page describes a Japan-first top 30 and reserves. Fetch current contents before relying on counts or order. Preserve grouped entries and exclude country/separator rows. For a group, confirm the actual recipient before composing a salutation; do not send the same message to everyone by default.

Match exact identity first, then normalized Unicode/case/spacing plus institution. If two matches or a changed affiliation remain plausible, ask which record. A shared surname alone is insufficient.

The page references in-progress hardware work and unfinished verification/physical design. Treat this as context requiring project evidence, not permission to claim a finished accelerator, UVM environment, tapeout, or benchmark result. Do not copy broad learning interests into the profile as verified proficiency.

## Access or content limits

Check truncation/unknown-block metadata. If the relevant row is unavailable, request that row or its link; do not infer it from a nearby row. If the connector is unavailable, use an authorized browser fallback or supplied text. Do not create a replacement database automatically.

Current setup work is read-only in Notion. Later logging must be requested; see [tracker-integration.md](tracker-integration.md).
