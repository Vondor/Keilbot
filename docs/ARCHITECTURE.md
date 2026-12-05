# Architecture

<!-- Keep this current with every structural change; agents read it before planning. -->

## Overview
Not designed yet: the stack and structure are decided in M0 (Q-001). The product direction is D-007 (`docs/VISION.md`). Keilbot runs as a 24/7 service on the fraternity's own machine (Raspberry Pi, Linux server, Windows or a cloud instance, #6). The expected parts are a listing updater, site adapters (one per listing site), an application inbox, an overview for the Keilwart, a screening helper and, later, accounts.

## Components
| Component | Responsibility | Depends on |
|---|---|---|
| Listing updater (planned, #5) | Refresh or repost the Keilwart's listings on schedule, as a service that runs around the clock | Site adapters |
| Site adapters (planned, #7) | One replaceable part per listing site (WG-Gesucht, ImmoScout24, others later) behind one common interface; a broken adapter does not stop the others | Site access (human gate: outside services; plugin interface) |
| Overview (planned, #4) | Web GUI (D-006): all listings and all applications of the house in one view, served by the 24/7 service to a browser | Application inbox |
| Accounts (later, #8) | Sign-in with username and password for the people of one fraternity | Human gate: credentials and cryptography |
| Application inbox (planned) | Collect applications per listing in one place | Listing updater |
| Screening helper (planned) | Short, explainable summary per application; never decides | Application inbox |
| Fraternity directory (optional, R-19 to R-21) | Public map and list of fraternities that publish a profile from their installation, filters by declared criteria, free rooms; optional central directory server, operator responsible for content; built by outside contributors (D-018) | Opt-in per installation; map tiles and publishing are network access (human gate) |

## Data storage
SQLite by default; MySQL/MariaDB or PostgreSQL if the fraternity chooses (D-012). Shipped containers-first as a Debian-based, Amazon ECS-ready container image with a compose file (D-011, D-025, D-027, R-45), alongside Flatpak and Snap packages for Linux (D-026, R-43).
Applicants' data stays on the owner's machine unless the owner decides otherwise, is versioned with migrations from the first Beta, and is deleted after a configurable period (AGENTS.md 3.1, rule 13).

## Boundaries
Network access only to the listing platforms the owner configures (human gate). No telemetry. Screening output is a suggestion, never stored as a decision without the owner's confirmation.
