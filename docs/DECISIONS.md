# Decisions

One row per decision. Numbers are handed out by the coordinator and never reused. Rephrase the owner's words; attribute by question number, and say who decided (the owner, or the AI by tool and model).

**Reserved rows.** Every handed-out number exists here as a `Reserved` row (written by the first PR of a Sprint or phase, plus a spare block for fix agents). A PR replaces its own row and never appends at the end, so parallel PRs do not conflict.

| ID | Date | Decision | Why | Source (Q-n / PR) |
|---|---|---|---|---|
| D-000 | 2026-12-05 | The product is called Keilbot. | Name of the repository the owner created. | owner, repository |
| D-001 | 2026-12-05 | Licence: AGPL-3.0-or-later for code and docs. | Owner chose it; it also covers running Keilbot as a hosted service. | owner, setup PR |
| D-002 | 2026-12-05 | Repository follows the team's product standard: this file set, CI with sign-off and REUSE checks, standard labels and repository settings. | Owner asked for the project standards. | owner, setup PR |
| D-003 | 2026-12-05 | Open contribution model: anyone (people and their AI agents) proposes requirements, proposals, definitions, bugs and questions as issues with the matching form; only the owner, as maintainer, accepts or declines them; accepted items are recorded in `docs/REQUIREMENTS.md`, `docs/DECISIONS.md`, `docs/GLOSSARY.md` or `AGENTS.md` section 5 (AGENTS.md, "Start here"). | The owner wants many people to add requirements, approaches and definitions while he makes the decisions. | owner, project thread; made by Claude (Opus 5.5) |
| D-004 | 2026-12-05 | CI content check: a blocking English and German check for abusive wording in everything a pull request adds and for protected characteristics in source code, a flag (`needs-moderation`) for abusive issue and pull request text, and an optional, advisory AI review that runs only when the owner adds an `ANTHROPIC_API_KEY` secret (`.github/content-check/README.md`). Keilbot takes no political side: violent extremism of any direction is blocked, political advocacy of any direction is flagged as off-topic; equal treatment under the AGG is a legal requirement, not politics. | The owner wants CI to keep racism, sexism, harassment and similar content out of the code; word lists are free and fast but blind to context, so subtler cases such as discriminatory screening logic go to the optional AI review, and only unambiguous words block, to spare legitimate contributors. | owner, project thread (request); made by Claude (Opus 5.5) |
| D-005 | Reserved | spare number: the coordinator hands it out; the PR that records the decision replaces this row | | |
| D-006 | Reserved | spare number: the coordinator hands it out; the PR that records the decision replaces this row | | |
| D-007 | Reserved | spare number: the coordinator hands it out; the PR that records the decision replaces this row | | |
| D-008 | Reserved | spare number: the coordinator hands it out; the PR that records the decision replaces this row | | |
| D-009 | Reserved | spare number: the coordinator hands it out; the PR that records the decision replaces this row | | |
| D-010 | Reserved | spare number: the coordinator hands it out; the PR that records the decision replaces this row | | |

# Open questions

| ID | Asked by | Question | Options (R = recommended) | Kind (1 or 2) | Answer |
|---|---|---|---|---|---|
| Q-001 | Claude (Opus 5.5) | Which stack: language, UI (web, desktop or chat bot), storage, platforms? | Decide in M0 planning after the owner names the listing platforms and how they want to use it | 1 | |
| Q-002 | Claude (Opus 5.5) | What is the homepage? | R: the GitHub repository | 2 | |
| Q-003 | Claude (Opus 5.5) | Sign-off identity and merge authority: sign off in the owner's identity and allow self-merge of non-gated PRs on green, as for KassenSturz? | R: same as KassenSturz; or agents never merge (as for the RSS widget) | 1 | |
| Q-004 | Claude (Opus 5.5) | Confirm the drafted mission, principle 1, hard rules 11 to 14 and non-goals in `AGENTS.md`. | R: confirm as written; or edit | 1 | |
| Q-005 | Claude (Opus 5.5) | Stay a public repository, given that the product handles applicants' personal data (none of it ever goes into the repository)? | R: public is fine while no real data is in the repo; or private | 2 | |
