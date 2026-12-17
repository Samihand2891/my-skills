# My Skills

Reusable agent skills. Each skill lives in `skills/<name>/`, where `<name>` matches the `name` field in `SKILL.md`.

## Install

Clone this repository, then copy the skill folder into your agent's skills directory. For Codex on Windows, for example:

```powershell
git clone https://github.com/Samihand2891/my-skills.git
Copy-Item -Recurse -Force .\my-skills\skills\professor-email-outreach "$HOME\.codex\skills\professor-email-outreach"
Copy-Item -Recurse -Force .\my-skills\skills\socratic-design-partner "$HOME\.codex\skills\socratic-design-partner"
```

Each installed folder must contain its `SKILL.md` at the top level. Restart or refresh your agent's skill catalog after installation.

## Socratic Design Partner

Use [Socratic Design Partner](skills/socratic-design-partner/SKILL.md) to learn a system while choosing its design parameters. It keeps a discussion list and decision record, traces the effects of changes, and produces a system flow and research questions. It has no script or external dependency. Its [change log](skills/socratic-design-partner/ChangeLog.md), [decisions](skills/socratic-design-partner/Decisions.md), and [flow](skills/socratic-design-partner/Flow.md) document how the skill itself evolves.

## Professor Email Outreach

This skill uses an existing Notion shortlist and paper map to research selected professors, draft and review outreach, and plan follow-ups. It includes an optional local email linter:

```powershell
python .\my-skills\skills\professor-email-outreach\scripts\lint_email.py draft.txt --template A --surname FamilyName
```

The linter uses Python 3 standard library modules. The Notion connector and access to your own shortlist are needed for live records. The source PDF discussed in `references/source-guide.md` is not distributed here. Configure your own page and provide the guide if you want to consult the original.

See [SKILL.md](skills/professor-email-outreach/SKILL.md) for behavior and [ChangeLog.md](skills/professor-email-outreach/ChangeLog.md), [Decisions.md](skills/professor-email-outreach/Decisions.md), and [Flow.md](skills/professor-email-outreach/Flow.md) for maintenance history.

## License

The original files in this repository are MIT licensed; see [LICENSE](LICENSE). External papers, web pages, and the unbundled source guide retain their own rights.
