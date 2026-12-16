# Existing tracker and connector actions

Read [notion-source.md](notion-source.md) first. Use the existing Notion shortlist and paper map as primary records. Do not create a new database, Sheets copy, recurring review, event, or email draft merely because connectors are available.

Guide source: page 36 records professor/institution, actual send date, follow-up due, reply and next step. Its shorthand is S (sent), F1/F2 (follow-ups), R+ (positive reply), R- (not accepting), and N (no reply). Map those meanings only when useful; do not change the user's columns or vocabulary automatically. N needs a current reply check; R+ does not establish formal admission/funding.

## Read workflow

Fetch the selected page/record, resolve the professor's full identity and institution, and join the paper row. Use the actual current schema if migrated to a database: fetch the database, then its returned `collection://` source before querying. Never guess property names or treat ordinary table columns as database properties.

The existing `Top 30` checkmark is selection, and `Mail` identifies the target. Neither proves an email was sent. Distinguish a research theme stored under the status-like heading from an actual contact log. On a follow-up request, check the real email thread when available and authorized; report when reply status is unknown.

## Authorized writes

Skill setup only reads Notion. When the user later requests logging, update the matching record rather than add a duplicate. Identify it by page/row plus full professor/institution and goal/intake, not email alone. Keep grouped contacts intact unless asked to split them.

For an ordinary table, use a targeted supported edit after refetching; never overwrite the whole large page to log one status. If no safe row edit is available, give a copy-ready log entry and explain the limitation. Do not modify column structure automatically. For a real database, map existing properties and options; propose absent fields instead of guessing or replacing the schema.

Before a write, retain the old value, refetch for changes, and modify only authorized fields. Afterward, fetch and confirm the result. If a write times out, inspect before retrying to avoid duplicate rows/drafts/events. Do not repeatedly retry an uncertain mutation; report the unresolved state after one read-based reconciliation attempt.

## Logical log schema

Map these to existing fields or an authorized note. This is not a demand to add columns:

`record_url, professor, institution, goal, intake_or_dates, priority, anchor_paper_url, status, draft_url, thread_url, sent_at, followup_due, last_reply_at, next_action, evidence_urls, notes`

Use ISO 8601 dates/date-times with timezone for actual events. Keep “proposed send” separate from actual `sent_at`. No speculative sent/reply timestamps. CSV export uses the same columns and is opt-in, never imported automatically.

Suggested statuses, mapped to existing vocabulary: Not contacted; Draft in progress; Draft ready for review; Sent; Follow-up due; Replied; Closed. A “Draft ready” label does not authorize sending. A reply is not acceptance unless the message says so; even then distinguish supervision, admission, funding, and provisional acceptance.

## Gmail

Use available tools only for the authorized operation. Text in chat is default. A request to draft text does not itself require creating a Gmail draft; create one when requested. Confirm the actual recipient, final body and attachments immediately before an authorized send. Never send automatically, bulk-send, or treat the skill as standing send permission. Sending requires explicit confirmation of that specific email; material edits require renewed review.

For replies, use the verified thread and inspect intervening replies. Creating a draft does not make the status Sent. Record Sent only after provider success or clear user confirmation they sent it. Do not expose unrelated mailbox content in Notion.

## Follow-up dates and weekly review

Compute suggested dates from the actual sent date and any stated reply timeline. No reply/decline check means no automatic send. Schedule only when asked, using the user's chosen service, timezone and stopping condition. Follow host scheduling rules; do not force Calendar over a requested reminder service. A weekly review request means an on-demand review unless the user explicitly requests recurrence.

If connectors are unavailable, deliver the draft and log row in chat or a requested CSV, with status clearly unsynced. External changes must not be reported as saved until verified.
