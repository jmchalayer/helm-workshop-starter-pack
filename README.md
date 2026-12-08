# Helm workshop starter pack

Build a second brain that remembers your context and helps you plan around your goals.

Start with `START-HERE.md`. Choose work only or include personal priorities. Use your own local folder with Claude Code or Codex. Monolayer is optional.

## What's included

- A guided interview covering your context, direction and preferred coaching style.
- Daily inbox briefing, using an authorised connection when available.
- Morning planning and evening reflection.
- Weekly review and planning.
- Quarterly or rolling 90-day goal planning.
- An optional yearly review.

All seven skills are included in full. Your context files are created from answers you review. The starter contains no participant profile or preset coaching persona.

## Getting started

Create an empty folder, open it as a project in your coding app, and start a chat inside that project. Follow the workshop board's setup prompt to install the pinned release. If you already have the unpacked starter, use the interview prompt in `START-HERE.md`.

Keep your personal working folder private. Do not push it to the starter repository. Downloading the starter does not connect accounts, access email or schedule a briefing. Calendar access is optional for an inbox-only briefing.

## Release status

Version 0.1.0-rc.3 is a workshop release candidate. It adds an essentials-only onboarding route and later continuation, preserves the chosen task system with Todo.md as the default, keeps dated briefing history, and uses the latest suitable earlier briefing when the target day has none. All source and native skill copies match. Synthetic local rehearsals in Claude Code and Codex covered installation, onboarding, fresh-chat retrieval, daily planning, corrections and missing inbox access. The revised interview and latest workflow changes have passed structural checks but still need an application rerun. The yearly-review skill remains pending the facilitator’s planned revision.

Live inbox connections, unattended scheduling, Monolayer retrieval and the published download flow remain to be verified. Existing global app instructions may affect coaching; check the saved preferences in a fresh chat.

## Maintaining the starter

Full skill sources live in `skills/`. Run `python3 scripts/build.py` from the source repository to regenerate identical copies in `.agents/skills/` and `.claude/skills/`, the installation manifest and the participant ZIP in `dist/`. Python is needed for maintaining the release, not for using its skills. The participant ZIP excludes this build script.

MANIFEST.json describes the original installed files. Onboarding intentionally changes instructions and creates personal context, so it is not an integrity baseline for a personalised brain.

## Licence

Provided as is for Helm Workshop participants. Feel free to fork and adapt for your own use.
