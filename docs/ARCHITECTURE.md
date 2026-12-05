# Architecture

<!-- Keep this current with every structural change; agents read it before planning. -->

## Overview
Not designed yet: the stack and structure are decided in M0 (Q-001). The expected parts are a listing updater (refreshes or reposts the owner's room listings), an application inbox (collects applications for a listing) and a screening helper (summarises each application for the owner, who decides).

## Components
| Component | Responsibility | Depends on |
|---|---|---|
| Listing updater (planned) | Refresh or repost the owner's listings on the platforms the owner uses | Platform access (human gate: outside services) |
| Application inbox (planned) | Collect applications per listing in one place | Listing updater |
| Screening helper (planned) | Short, explainable summary per application; never decides | Application inbox |

## Data storage
Applicants' data stays on the owner's machine unless the owner decides otherwise, is versioned with migrations from the first Beta, and is deleted after a configurable period (AGENTS.md 3.1, rule 13).

## Boundaries
Network access only to the listing platforms the owner configures (human gate). No telemetry. Screening output is a suggestion, never stored as a decision without the owner's confirmation.
