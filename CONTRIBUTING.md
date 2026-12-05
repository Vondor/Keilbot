# Contributing to Keilbot

Thank you for helping. Keilbot is open to requirements, approaches and definitions from anyone; the maintainer decides what is accepted. Please read `AGENTS.md` first: it holds the project's rules for every contributor, human or AI.

## Adding an idea

Everything starts as an issue with the matching form: **Requirement**, **Proposal**, **Definition**, **Bug report** or **Question**. Which one fits, how the maintainer decides, and where an accepted item is recorded is explained in [`AGENTS.md`, "Start here: how to add something"](AGENTS.md#start-here-how-to-add-something).

- Search existing issues first, and keep to one item per issue.
- Examples are invented. Never post real personal data: no real applicant, listing, address, platform account or company.
- If an AI wrote or drafted your issue or pull request, name the tool and model in the "Made by" field.

## Pull requests

**Code contributions are not open yet** (`AGENTS.md`, path 3, D-009): until at least 13 December 2026 Keilbot takes ideas, definitions and requirements as issues only. The maintainer announces when code opens; the rules below apply from then.

**Pull requests are made by AI agents only** (`AGENTS.md`, path 3, D-008). Work with an AI agent of your choice: it reads `AGENTS.md`, builds the change and opens the pull request; you review its work, submit it and sign off. A pull request whose "Made by" section does not name the agent's tool and model is not merged.

- Requirements, definitions and Keilwart experience are **issues first**; a pull request that records one comes only after the maintainer accepted the issue. Code drops are analysed by the project's engineers (D-019).
- Link the accepted issue your change builds on. A change for an item that is not accepted yet can be a draft pull request to show the idea; it is not merged before the maintainer accepts the item.
- Branch from the current default branch; one single-purpose change per pull request; Conventional Commits.
- Sign off every commit (`git commit -s`) under the Developer Certificate of Origin, as the person who submits it. If an AI agent helped, you are still the author who signs off.
- Fill in the pull request template completely, including the whole "Human gates" list.
- Run the formatter, linter and tests before you push. Never commit secrets.
- Only the maintainer merges pull requests from outside the maintainer's own agent team.
- A content check keeps abusive wording and screening logic based on protected characteristics out of Keilbot. If it catches something legitimate, see [`.github/content-check/README.md`](.github/content-check/README.md).

Issues and pull requests are written in English or German. Planning an integration with closed-source software or a listing platform? Open a Proposal first, so you do not spend time on work that cannot be merged.
