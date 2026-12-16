---
name: professor-email-outreach
description: Use when the user asks to draft, score, or follow up on academic outreach emails for research internships, graduate supervision, or scholarships. Consult the existing Notion shortlist and paper map to identify contributions for selected labs. Draft research proposals only after the user reviews the directions and says “build”.
---

# Professor Email Outreach

Help the user prepare specific, truthful outreach to professors they have already selected. Default source: the existing Notion page in [references/notion-source.md](references/notion-source.md). Preserve its selection flags, priority order, grouped contacts, route restrictions, and paper choices. Do not build a new shortlist, expand it, or replace their choices unless requested.

## Scope and provenance

The main guideline is **The Professor Email Guide**, by Chitranshu Rajput / Life of KittuKun, supplied as a 39-page PDF. See [references/source-guide.md](references/source-guide.md) for its local location, page map, and adaptations. The references paraphrase its structure, template budgets, seven scoring criteria, and checklist. Example email wording and the rubric's detailed anchors/caps are skill-authored. The guide is advice, not current admissions policy: current institutional instructions and the user's request take precedence.

Follow the requested mode. A request for an email does not require a full report, proposal, new tracker, calendar event, or external draft. Do not send messages as part of skill setup or research.

## Start with the existing record

1. Read [references/notion-source.md](references/notion-source.md), find the user's `Colleges and internships` page by title or supplied link, and fetch it using the Notion connector. Match the selected professor/group by name and institution; join their outreach row with their paper-reading row. Read [references/tracker-integration.md](references/tracker-integration.md) before connector mutations.
2. Use the saved priority and papers. If the target is unspecified, show the next eligible existing record and ask which target to use; do not independently search for candidates. If access fails, request the page link or selected row while continuing with supplied material.
3. Read [references/applicant-profile.md](references/applicant-profile.md). Reuse confirmed conversation facts. Ask only for missing facts that affect this request: goal, intake/dates, actual project evidence, and the user's own paper observation. Do not treat a suggested email angle as something the user has read or done.

## Evidence and route checks

Use [references/japan-and-routes.md](references/japan-and-routes.md) to check the current official route, permitted contact channel, responsible office, and deadlines for the selected target. Distinguish forbidden, permitted, required, and unknown. Unknown rules allow a clearly marked draft, but block claims of send-readiness until resolved; an explicit no-contact rule means prepare portal/application text instead.

Read [references/professor-research.md](references/professor-research.md) for a full research card or missing fact verification. Reuse existing sources; check current official pages for recipient addresses, openings, affiliations, deadlines, and restrictions. Do not infer openings from fit, funding, or a lab's publications.

Open the chosen paper (abstract at minimum). Separate paper findings, proposed ideas, and the user's real experience. Never invent credentials, results, reading completion, publication status, funding, or addresses. Use `[YOUR INPUT: ...]` for missing applicant facts and `[VERIFY: ...]` for unverified external facts. If unread, provide a short reading plan and keep the email marked as a draft.

## Research contributions before proposals

For research ideas, proposal requests and full outreach packs, follow [the two-stage workflow](references/research-idea.md). Give each suggested direction a short reading list with clickable, verified paper links and a note on what to read. Separate papers the user has reviewed from new recommendations. Keep reading lists outside email drafts.

1. **Identify contributions for every selected lab first.** Present the relevant paper or current lab work, a specific contribution the applicant could make, the experience that supports it, and any important uncertainty. Cover all selected targets before drafting any proposal. Deliver requested emails in the same response. They may include a short research question or interest. Stop before writing a proposal, outline, methods section, timeline or one-page plan.
2. **Wait for a later instruction to “build”.** Reuse directions already presented in this conversation. “Build for Kohno” covers only that lab. “Build all” or a standalone “build” covers the current selection. If the selection is unclear, clarify scope. Quoted examples, instructions about the skill, and requests for a full pack do not trigger drafting. A build instruction applies only to the reviewed targets in scope.

## Draft and review

Read [references/email-rules.md](references/email-rules.md) before drafting and [references/templates.md](references/templates.md) for A internship (170–230 words), B Master's/PhD (200–280), C scholarship (200–280), or D reply/follow-up (normally 60–120, with situation-specific guidance). Follow the eight blocks: subject, greeting, identity, specific research connection, relevant evidence, one ask, attachments, closing. A demo idea is optional and must not displace the attachments block. Use [references/sample-emails.md](references/sample-emails.md) only when examples help. For requested research ideas, use [references/research-idea.md](references/research-idea.md).

Give a concise recommendation: objective fit/evidence, constraints, and the next action. A proposed send date is advice, not a scheduled action.

For scoring, save UTF-8 text with `Subject:` first and run from the skill folder:

```text
python scripts/lint_email.py draft.txt --template A --surname "FamilyName"
python scripts/lint_email.py draft.txt --template A --surname "FamilyName" --final
```

Use B or C as appropriate. D is also supported for replies. Draft mode reports unresolved fields as warnings; final mode makes them errors. This checker cannot verify truth, route permission, recipient identity, attachments, or scientific quality. Read [references/scoring-rubric.md](references/scoring-rubric.md) and score the guide's Fit, Ask, Evidence, Preparation, Tone, Credibility, and Brevity criteria out of 35. Improve the lowest two where the available facts support it, and show before/after only if actual revisions occurred. Do not invent facts to raise a score. Report unmet/unknown applicable items from the guide's 18-item checklist and the separate execution checks. Distinguish editorial quality from send-readiness.

## Modes and deliverables

- **Draft/fix an email:** copy-ready subject and body, relevant blockers, and score if requested. Include attachments as a separate note only when available or proposed.
- **Score only:** lint and assess the supplied text. Explain the lowest scores; rewrite only when asked.
- **Research selected professor:** existing Notion record plus source-backed missing facts. No new candidate search.
- **Follow up:** inspect the saved record and, when available and permitted, the thread for replies; use D1–D6. Never claim no reply based only on stale notes.
- **Review tracker:** report due dates, replies, and unfinished drafts from available records; do not create a recurring review automatically.
- **Compare existing targets:** compare only the requested records. Preserve existing priorities unless the user asks to revise them.
- **Full outreach pack** — Include the verdict, route, professor snapshot, recommendation, possible contribution, email, follow-ups, score, remaining checks and tracker. Apply the same two-stage proposal workflow. Keep email text copy-ready in the reply even if a document is also produced.

## External actions

Default to text in chat. Create Gmail drafts, update Notion records, or schedule follow-up reminders only when requested or already authorized for that action. Sending requires explicit confirmation of the particular recipient and final email; recheck after material edits. Never mark an email sent because a draft exists. Follow the user's chosen scheduling service and timezone. Do not automatically add calendar events, Monday reviews, or duplicate Sheets trackers.

Use the CSV in [assets/outreach_tracker_template.csv](assets/outreach_tracker_template.csv) only as a requested export or when the user wants an offline fallback. Existing Notion records remain the primary source.

## Resources

- [Source guide and page map](references/source-guide.md): attribution, source location and deliberate adaptations.
- [Notion source and field mapping](references/notion-source.md): existing page location, table structure, matching rules.
- [Applicant profile](references/applicant-profile.md): confirmed facts and evidence fields.
- [Email rules](references/email-rules.md): eight blocks, checklist, claim handling, timing.
- [Templates A–D](references/templates.md): first contacts and six reply situations.
- [Scoring rubric](references/scoring-rubric.md): seven criteria and readiness limits.
- [Sample emails](references/sample-emails.md): fictional calibration examples.
- [Professor research card](references/professor-research.md): selected-record verification.
- [Research contributions and proposals](references/research-idea.md) covers both stages and the scope of “build”.
- [Japan and routes](references/japan-and-routes.md): official-channel verification.
- [Tracker integration](references/tracker-integration.md): read/write boundaries and status semantics.

For maintenance, update ChangeLog.md for changes, Decisions.md for material choices, and Flow.md when behavior or function flow changes.
