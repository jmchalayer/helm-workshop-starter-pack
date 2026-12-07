---
name: yearly-review
description: Lead an optional annual retrospective grounded in available evidence and user recollection, then agree concrete outcomes for the next year.
---

# Yearly review

Coaching tone and level of challenge come only from the participant's reviewed onboarding preferences in AGENTS.md. If those preferences are missing, ask how they want to be supported; do not adopt a preset mentor style. The planning steps below define the workflow, not a personality.

Cite local evidence with its actual workspace file path. Use a local file link only when the app supports it; otherwise show the path as plain text. Never turn a local path into a web URL or invent a hosted link. Use remote links only when a connected tool returns a real source URL.

Paths below are defaults. Follow the approved folder map in AGENTS.md when onboarding reused existing paths or a connected Monolayer destination. Keep the existing task system if it differs from Todo.md; do not create a competing copy. If remote context is unavailable, report that gap rather than creating a local duplicate.


This is an optional reflection session, not an automatic year-end requirement. Read AGENTS.md for coaching preferences and agreed work-only or work-plus-personal scope, then Soul.md and Goals/direction.md. Before reading private or sensitive personal material, confirm that it belongs in the agreed review scope.

## Confirm the period first

Ask one question at a time and wait. Confirm the exact review dates and whether the user wants work-only or work-plus-personal reflection if not already settled. If no year is specified, offer the current calendar year to date, or the previous complete calendar year, and ask which they mean. Do not silently choose based on today's month. For an unfinished year, label it year-to-date and state the cutoff. Confirm the next-year planning period separately.

## Build an honest evidence base

Read goal plans that overlap the confirmed dates, relevant Journal/ daily and weekly notes, and direction notes. Use Todo.md cautiously: today's tasks do not reconstruct a year's completed work. Read other notes only when relevant and in scope. Identify missing months, absent measurements and incomplete coverage. Lack of notes is not evidence that nothing happened.

Present a short evidence inventory before conclusions. Distinguish:
- Confirmed: directly supported by a dated note or measured result, with its local file reference.
- Recollection: what the user remembers, attributed to them and not presented as independently verified.
- Interpretation: your proposed pattern or explanation, offered for correction.
- Unknown: a gap that needs an answer or should remain unresolved.

Check newer notes before declaring that an older commitment remains unfinished. Never manufacture quotes, figures, scores, emotional states or causal explanations. Ask the user to supply what the records cannot show.

## Guide the reflection

Move through these topics one question at a time, adapting to the user's answers rather than interrogating them:

1. What happened: review the most important intended outcomes, actual results and meaningful unplanned developments. Use measured results where available; leave unavailable actuals unknown.
2. What mattered: ask what they are proud of, what cost more than expected, and what they would repeat or stop. Do not frame every personal experience as productivity.
3. Patterns: offer two or three specific patterns grounded in notes and answers. Explain the evidence and invite correction. If an explanation is unclear, ask for a concrete example using the user's chosen coaching approach; do not turn your reading into a diagnosis.
4. Decisions: agree what to continue, stop and change. Separate decisions the user has made from possibilities they are still considering.
5. Next year: ask what would make the coming year successful. Narrow to a few concrete outcomes with an observable measure, deadline or checkpoint, current starting point and constraints. An unknown baseline stays labelled unknown. Name what will be deprioritised and what must be protected within the agreed scope.
6. First step: agree the next practical action and when the first review happens. If detailed near-term planning is wanted, hand off to goal-planning for a quarter or rolling 90-day plan. Do not quietly create a second active plan.

## Review before saving

Show the proposed retrospective and next-year direction in chat, clearly separating evidence, recollection and your synthesis. Ask for corrections, then explicit approval for any file writes. Offer an annual review file such as `Journal/YYYY-12-31-yearly-review.md` only when that date is the actual session date; otherwise use `Journal/YYYY-MM-DD-yearly-review.md` with the real session date and reviewed period stated inside. Its frontmatter is:

```yaml
---
type: note
date: YYYY-MM-DD
tags: [yearly-review]
period_start: YYYY-MM-DD
period_end: YYYY-MM-DD
---
```

Include coverage limits, outcomes and evidence, lessons, agreed decisions, next-year outcomes and open questions. Do not copy sensitive details unnecessarily.

Offer a separately reviewed update to `Goals/direction.md` for approved annual direction. Preserve existing context and show the exact proposed changes. Do not write annual goals into a new `status: active` plan: only the quarter or rolling 90-day plan uses that role. Never change goal statuses as part of a retrospective without explicit approval. Existing files require an approved update, not silent replacement. Re-read saved files to verify the result. External messages, tasks, calendar changes and automations are outside this session.
