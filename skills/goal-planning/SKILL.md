---
name: goal-planning
description: Coach a focused quarterly or rolling 90-day plan through a one-question-at-a-time interview, then save only reviewed, approved goals.
---

# Goal planning

Coaching tone and level of challenge come only from the participant's reviewed onboarding preferences in AGENTS.md. If those preferences are missing, ask how they want to be supported; do not adopt a preset mentor style. The planning steps below define the workflow, not a personality.

Cite local evidence with its actual workspace file path. Use a local file link only when the app supports it; otherwise show the path as plain text. Never turn a local path into a web URL or invent a hosted link. Use remote links only when a connected tool returns a real source URL.

Paths below are defaults. Follow the approved folder map in AGENTS.md when onboarding reused existing paths or a connected Monolayer destination. Keep the existing task system if it differs from Todo.md; do not create a competing copy. If remote context is unavailable, report that gap rather than creating a local duplicate.


Read AGENTS.md for coaching style and agreed work-only or work-plus-personal scope, Soul.md for identity, Goals/direction.md for annual or broader direction, all goal files with `status: active`, recent Journal/ weekly plans and Todo.md. Missing context is a question, not permission to invent it. Ask before reading sensitive personal material outside the agreed scope.

## Establish the planning window

Ask one question at a time and wait for the answer. Confirm whether the user wants a calendar quarter or a rolling 90-day plan, and confirm inclusive start and end dates. For a rolling plan, 90 inclusive days means the end is start plus 89 days. Do not assume a new quarter because a boundary is approaching. If there is no previous plan, begin with current reality rather than fabricating a retrospective.

Inspect active plans and their dates. If multiple are active, or a plan is expired, show the conflict and agree which should remain current. Never silently archive, overwrite or activate plans. Draft all proposed status transitions with the new plan for review. Keep one selected active plan. It may be upcoming if the user deliberately chose that horizon; label it upcoming and capture any preparation before its start. Additional alternatives stay draft until the user approves activation and corresponding status changes.

## Run the interview

Progress through these topics conversationally, one question per turn. Do not dump a questionnaire or write the plan before answers are clear.

1. Previous period: what actually happened against each outcome? Separate measured evidence, user recollection and unknowns. Record baseline, target, actual and source where available. Do not invent scores or call an undocumented result a failure.
2. Learning: what worked, what stalled and what changed? Offer a small number of evidence-backed patterns as your interpretation. Check newer notes before treating old commitments as current.
3. Next period: what would make these dates a success, in one sentence? How does that connect to Goals/direction.md? If there is no broader direction, ask for a provisional direction and label it as such.
4. Choices: gather candidates, then propose one to three objectives and ask the user to choose their priority order. Ask what will be deferred. Explain any capacity conflict using their chosen coaching approach, then respect their considered decision.
5. Proof: for each objective agree two or three measurable results. Each needs a baseline or an explicit unknown, target, deadline, measure/source, accountable owner and a practical review rhythm. Agree what counts as achieved, partial or not achieved for that result; use numerical scoring only if it is useful and the user chooses it. Do not import a fixed scoring scale. Use observable binary completion when a numeric measure would be artificial. Keep actions separate from outcomes.
6. Capacity: check realistic focused time, fixed commitments, dependencies and constraints. Agree the first weekly actions and what gets cut if capacity shrinks. Ask about personal commitments only within the selected scope.
7. Review: present the full proposed plan, file paths and every status transition. Resolve open questions before asking for explicit approval to save.

## File contract

Quarterly path: `Goals/YYYY-QN-okrs.md`, with N from 1 to 4. Rolling path: `Goals/YYYY-MM-DD-90-day-plan.md`, using the start date. Both use this frontmatter, replacing placeholders with confirmed values:

```yaml
---
type: okrs
date: YYYY-MM-DD
tags: [goals]
status: active
period_start: YYYY-MM-DD
period_end: YYYY-MM-DD
---
```

The body contains the period theme, context and connection to direction, ranked objectives and measurable results, deferred work, capacity and constraints, first weekly actions, and review rhythm. Mark agent suggestions and interpretations clearly; do not attribute them to the user. Link to existing notes only when relevant and verified. Do not require project templates or create extra files automatically.

Show the whole draft before writing. Approval must cover both the new file and changes to any existing plan. If a target file already exists, propose an update and preserve its content; never overwrite without explicit approval. After approved writes, re-read the affected files and verify dates, fields and that exactly one selected plan has `status: active`. If any write fails, report the partial state and reconcile it before proceeding. Never announce successful activation while conflicting active files remain.

Offer, rather than automatically make, updates to Goals/direction.md, Todo.md or Journal/. Goal planning does not create external tasks, send messages or set up automation.
