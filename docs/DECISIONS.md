# Decisions

One row per decision. Numbers are handed out by the coordinator and never reused. Rephrase the owner's words; attribute by question number, and say who decided (the owner, or the AI by tool and model).

**Reserved rows.** Every handed-out number exists here as a `Reserved` row (written by the first PR of a Sprint or phase, plus a spare block for fix agents). A PR replaces its own row and never appends at the end, so parallel PRs do not conflict.

| ID | Date | Decision | Why | Source (Q-n / PR) |
|---|---|---|---|---|
| D-000 | 2026-12-05 | The product is called Keilbot. | Name of the repository the owner created. | owner, repository |
| D-001 | 2026-12-05 | Licence: AGPL-3.0-or-later for code and docs. | Owner chose it; it also covers running Keilbot as a hosted service. | owner, setup PR |
| D-002 | 2026-12-05 | Repository follows the team's product standard: this file set, CI with sign-off and REUSE checks, standard labels and repository settings. | Owner asked for the project standards. | owner, setup PR |
| D-003 | 2026-12-05 | Open contribution model: anyone (people and their AI agents) proposes requirements, proposals, definitions, bugs and questions as issues with the matching form; only the owner, as maintainer, accepts or declines them; accepted items are recorded in `docs/REQUIREMENTS.md`, `docs/DECISIONS.md`, `docs/GLOSSARY.md` or `AGENTS.md` section 5 (AGENTS.md, "Start here"). | The owner wants many people to add requirements, approaches and definitions while he makes the decisions. | owner, project thread; made by Claude (Opus 5.5) |
| D-004 | Reserved | spare number: the coordinator hands it out; the PR that records the decision replaces this row | | |
| D-005 | Reserved | spare number: the coordinator hands it out; the PR that records the decision replaces this row | | |
| D-006 | Reserved | spare number: the coordinator hands it out; the PR that records the decision replaces this row | | |
| D-007 | 2026-12-05 | Product direction: Keilbot is for the Keilwart of a student fraternity (or whoever lets the house's rooms). It shows all listings and all applications in one overview; a 24/7 service on the fraternity's own Raspberry Pi, Linux server, Windows computer or cloud instance keeps listings up to date; it works with any listing site (WG-Gesucht, ImmoScout24 and sites not known yet); a later version adds a sign-in per fraternity. The Keilwart role differs between fraternities and has its own document (`docs/KEILWART.md`). Detailed requirements are drafts (#4 to #9) until accepted. | The owner described the product this way. | owner, project thread; recorded by Claude (Opus 5.5) |
| D-008 | 2026-12-05 | Pull requests are made by AI agents only: a contributor's code reaches Keilbot through an AI agent that follows `AGENTS.md` and names itself in "Made by"; hand-written pull requests are not merged (`AGENTS.md`, path 3). | The owner wants every code change to go through agents that apply the project's rules. | owner, project thread; recorded by Claude (Opus 5.5) |
| D-009 | 2026-12-05 | Until at least 2026-12-13 the repository takes ideas, definitions and requirements only, no code contributions. After that the owner may open code contributions and announces it in `README.md` and `AGENTS.md` (path 3). | The owner wants the requirements and definitions settled before code is written. | owner, project thread; recorded by Claude (Opus 5.5) |
| D-010 | Reserved | spare number: the coordinator hands it out; the PR that records the decision replaces this row | | |

# Open questions

| ID | Asked by | Question | Options (R = recommended) | Kind (1 or 2) | Answer |
|---|---|---|---|---|---|
| Q-001 | Claude (Opus 5.5) | Which stack: language, UI (web, desktop or chat bot), storage, platforms? | Decide in M0 planning. Input from D-007: a 24/7 service on ARM Linux (Raspberry Pi), x86 Linux, Windows and a cloud instance (#6); a dashboard view (#4); listing-site adapters as plugins (#7); later accounts with passwords (#8) | 1 | |
| Q-002 | Claude (Opus 5.5) | What is the homepage? | R: the GitHub repository | 2 | |
| Q-003 | Claude (Opus 5.5) | Sign-off identity and merge authority: sign off in the owner's identity and allow self-merge of non-gated PRs on green, as for KassenSturz? | R: same as KassenSturz; or agents never merge (as for the RSS widget) | 1 | |
| Q-004 | Claude (Opus 5.5) | Confirm the drafted mission, principle 1, hard rules 11 to 14 and non-goals in `AGENTS.md`. | R: confirm as written; or edit | 1 | |
| Q-005 | Claude (Opus 5.5) | Stay a public repository, given that the product handles applicants' personal data (none of it ever goes into the repository)? | R: public is fine while no real data is in the repo; or private | 2 | |
| Q-006 | Claude (Opus 5.5) | Fraternities often set rules for who may rent a room in their house (for example members or prospective members only, students only, in some houses men only). Principle 1 and rule 12 forbid using protected characteristics. How should Keilbot handle such rules? | R: Keilbot stores and checks no eligibility rule; the listing text says what the fraternity wants and the Keilwart decides; or allow criteria that are not protected characteristics (membership, enrolment) as filters the Keilwart confirms; legal advice before anything else | 1 | |
| Q-007 | Claude (Opus 5.5) | The later sign-in per fraternity: one installation per fraternity with several users, or one installation serving several fraternities? | R: one installation per fraternity, which keeps the non-goal "no hosted multi-user service" (`AGENTS.md` 3.3); or a shared service, which changes that non-goal | 1 | |
