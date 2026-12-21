# My Skills

Reusable agent skills. Each skill lives in `skills/<name>/`, where `<name>` matches the `name` field in `SKILL.md`.

## Install

Clone this repository, then copy the skill folder into your agent's skills directory. For Codex on Windows, for example:

```powershell
git clone https://github.com/Samihand2891/my-skills.git
Copy-Item -Recurse -Force .\my-skills\skills\professor-email-outreach "$HOME\.codex\skills\professor-email-outreach"
Copy-Item -Recurse -Force .\my-skills\skills\socratic-design-partner "$HOME\.codex\skills\socratic-design-partner"
Copy-Item -Recurse -Force .\my-skills\skills\second-brain-builder "$HOME\.codex\skills\second-brain-builder"
Copy-Item -Recurse -Force .\my-skills\skills\cinematic-ppt "$HOME\.codex\skills\cinematic-ppt"
```

Each installed folder must contain its `SKILL.md` at the top level. Restart or refresh your agent's skill catalog after installation.

## Cinematic PowerPoint

Turn a topic or source brief into an editable PowerPoint with a visual story, intentional reveals, and speaker cues. Try `Use $cinematic-ppt to make a seven-minute PowerPoint about my five-stage CPU pipeline for a design verification interview.` [Skill instructions](skills/cinematic-ppt/SKILL.md)

## Second Brain Builder

Use [Second Brain Builder](skills/second-brain-builder/SKILL.md) to build or extend a local Obsidian-readable knowledge workspace. It adapts Karpathy's persistent wiki pattern to an existing project, preserves original sources, and guides capture, retrieval, maintenance, testing and an optional approved private backup. The [setup blueprint](skills/second-brain-builder/references/setup-blueprint.md) maps the supplied build document; the [existing approach](skills/second-brain-builder/references/existing-approach.md) is a dated snapshot that must be checked against the live project. The private vault itself is not included here.

## R2G EDA Skills

These four Codex skills adapt workflows from [ShenShan123/r2g-skills](https://github.com/ShenShan123/r2g-skills), licensed under MIT. They contain skill instructions only; they do not bundle the upstream EDA engine, installer, or scripts. Clone the upstream repository and check its current instructions before running a workflow.

- [eda-install](skills/eda-install/SKILL.md): dry-run and verify the supported EDA toolchain.
- [rtl-acquire](skills/rtl-acquire/SKILL.md): acquire, screen, synthesize, validate and gate pre-layout RTL corpora.
- [signoff-loop](skills/signoff-loop/SKILL.md): run RTL through physical implementation and signoff.
- [def-graph](skills/def-graph/SKILL.md): build and verify datasets from signed-off physical outputs.

Use `signoff-loop` for RTL-to-GDS work; use `def-graph` for post-layout datasets. `rtl-acquire` is for many pre-layout corpus candidates. `eda-install` provisions tools and is not a physical-design run.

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
