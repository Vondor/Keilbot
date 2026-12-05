# Proposals

A proposal describes an approach to a problem: a design, a technology choice, a workflow. Short proposals live entirely in their issue (form "Proposal"). A longer one also gets a file here, added by a pull request that links the issue.

- File name: `<issue number>-<short-name>.md`, for example `14-listing-refresh-schedule.md`.
- The file is a suggestion until the owner accepts the issue. Merging the file does not accept it; the owner's decision on the issue does, and it is then recorded as a row in `docs/DECISIONS.md`.
- Examples are invented. Never use a real applicant, listing, address, platform account or company.

Start the file with this block and keep its `Status` line current:

```markdown
# <Title>

- Status: proposed | accepted (D-n) | declined
- Issue: #<number>
- Requirement it serves: R-<number>, or "none yet"
- Made by: <name>, or <tool> (<model>) for <name>

## Problem
## Approach
## Alternatives considered
## Risks: privacy, fairness to applicants, platform terms
## Human gates it would touch (AGENTS.md 3.2)
```
