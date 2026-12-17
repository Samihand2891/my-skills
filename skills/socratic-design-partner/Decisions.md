# Decisions

## 2026-12-17 — Avoid agreement without analysis

- A design partner should state when a choice conflicts with the stated goals and explain the causal tradeoff, instead of mirroring the user's preference.
- Recommendations are conditional on objectives and evidence; there is no universal optimal parameter. New constraints or evidence may justify changing the recommendation.
- Keep a challenged decision open when the reason does not address the objection. An explicit informed insistence is a deliberate override, not evidence that the option became optimal. Record its consequences and continue.

## 2026-12-17 — Feedback and publication

- Use feedback from actual sessions to improve the skill when it exposes a reusable gap. Keep one project's design choices in that project's record so the skill remains broadly useful.
- Publish this reviewed version after the user's explicit instruction to push it. Future public pushes still require authorization.

## 2026-12-17 — Skill shape

- Name the skill `socratic-design-partner` to distinguish it from `socratic-tutor`: the user wants to learn while making design choices, not complete a mastery course.
- Keep the skill self-contained. It needs no script, template, or dependency on the installed tutor skill to guide a conversation.
- Ask one focused question at a time, while allowing direct teaching when the user lacks the prerequisite concept. This keeps the exchange useful for a beginner.
- Record parameter consequences and dependent decisions so a later revision does not leave contradictory parts of the design.
- Show the previous and new choice when a parameter changes, so the final flow can explain what the user changed and why.
- Produce a system flow at a checkpoint or at the end. The flow explains how the design works and marks uncertainty; it is not an implementation schedule.
- Leave the initial draft outside the Git repository until the user reviews and explicitly says to push it.
