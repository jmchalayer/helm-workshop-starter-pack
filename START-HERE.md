# Start here

1. Create a new empty folder for your second brain. Open or add that folder as a project in Claude Code or Codex, then start a new chat inside that project with local file access enabled. Mentioning a folder path in a chat does not select it as the workspace.
2. Paste the setup prompt from the workshop board. It will copy the starter files into this folder. If you already received the unpacked starter, use the prompt below instead.
3. Review each stage of your interview before it is saved. You can choose work only, skip questions and keep sensitive information private.
4. Open a fresh conversation in the same folder and run the handover check your coach gives you.

## Start the interview

```text
Read AGENTS.md, then read skills/helm-onboarding/SKILL.md in full. This is my personal copy of the Helm starter. Before writing, tell me the exact folder you are working in and check that it is the folder I intend to use. Run the onboarding interview one question at a time, let me choose work only or personal too, and save each section after I review it.
```

Your app's personal or global instructions also load in this folder. If the coach's tone or format in the fresh-conversation check doesn't match what you chose, check those first. If you keep global instructions, add one line to them rather than copying your coaching preferences: “In my second-brain folder, follow its AGENTS.md for coaching and format.”

If the app cannot see files, open the folder in its coding workspace. A normal chat without file access cannot create the local second brain. If skill menus do not refresh, start a new conversation or use the explicit file-reading prompt above.

## Use it tomorrow

- “Read skills/daily-briefing/SKILL.md and brief me on my inbox.”
- “Read skills/morning-planning/SKILL.md and help me plan today.”
- “Read skills/evening-reflection/SKILL.md and help me reflect on today.”
- “Read skills/weekly-planning/SKILL.md and help me plan my week.”
- “Read skills/goal-planning/SKILL.md and help me refine my goals.”
- “Read skills/yearly-review/SKILL.md and help me review my year.”

An inbox briefing needs an authorised email connection. If you do not have one, your coach should explain the gap. Planning can still work from tasks and availability you provide.

## Thursday's briefing

During the workshop, connect the account you choose, run a briefing manually, then ask to schedule it for your preferred morning time and timezone. Your coach must verify that your app actually supports the schedule and report what was created. A saved prompt alone is not an automation. Confirm whether your computer or app needs to remain running. Do not mark this ready until a test succeeds.

## Monolayer option

The workshop includes optional free Monolayer access. Ask the facilitator for access. If you choose it, identify the exact connected brain and destination before saving. Your coach must check retrieval in a fresh conversation. Keep one authoritative home for personal context; do not silently create both a remote and local brain.

## Your files

Soul.md holds your context. Goals holds your direction and active plan. Journal holds daily and weekly plans. Briefings holds inbox summaries. Todo.md holds tasks. Projects holds project context. Notes holds other captures. AGENTS.md holds your coaching preferences; CLAUDE.md tells Claude Code to read it.

Keep this working copy private. Do not push it to the public starter repository. Review what a connector can access before authorising it.

## After installation

MANIFEST.json verifies the original starter during installation. Onboarding intentionally changes instructions and adds your own files. Do not use the original manifest to reset a personalised brain.

Skills have complete copies for both apps. If you later customise a skill, update its source under skills/ and synchronise that skill to both .agents/skills/ and .claude/skills/. Do not maintain different versions accidentally.
