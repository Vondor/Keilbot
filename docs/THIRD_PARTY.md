# Third-party code and dependencies

Every direct dependency, with its licence, why it is needed, and who approved it (a human gate). Indirect and test-only dependencies must stay within the licence allowlist below, which CI enforces.

## Licence allowlist
Compatible with AGPL-3.0-or-later: MIT, BSD-2-Clause, BSD-3-Clause, Apache-2.0, ISC, Zlib, MPL-2.0, LGPL-2.1-or-later, LGPL-3.0-or-later, GPL-2.0-or-later, GPL-3.0-or-later, AGPL-3.0-or-later. Anything else needs the owner (human gate).

## Direct dependencies
| Name | Version | Licence | Why | Approved (Q-n / D-n) |
|---|---|---|---|---|
| `anthropic` (Python SDK), CI only: the optional AI content review | 2.17.0 | Apache-2.0 | Calls Claude for the advisory review (D-004); installed only in that CI job, never part of Keilbot | pending: owner, D-004 pull request |

## Code adapted from other projects
| File | Origin | Licence | Copyright | Approved |
|---|---|---|---|---|
