# Installing and running Keilbot

This is **path 1** in [`AGENTS.md`](../AGENTS.md#which-path-are-you-on): using Keilbot for your own fraternity.

**There is nothing to install yet.** Keilbot is in Alpha (project setup). This file says what is planned, so you can prepare, and it gets the real steps once there is a first release. Do not use a development version with real applications.

## How installing will work

**Containers first (D-011, D-025, D-027, R-45).** Keilbot will ship primarily as a Debian-based container image (ARM64 and x86-64) with a ready compose file. You install a container runtime (for example Docker or Podman) once, then start Keilbot with one command; the same setup works on every machine below. The image is also Amazon ECS ready (Fargate and EC2, non-root, read-only rootfs compatible, HTTP health check, `stdout`/`stderr` logs) with no AWS lock-in.

**Flatpak and Snap (D-026, R-43).** Alongside the container setup, Keilbot will also ship as a Snap package and a Flatpak package for Linux. Snap supports background service operation across reboots on headless 24/7 Linux hosts, servers, and Raspberry Pi; Flatpak targets Linux desktop sessions using standard sandbox portals. Both keep applicants' data local on your machine with no telemetry.

**Database (D-012).** Keilbot uses SQLite by default, which needs no setup. If your fraternity already runs MySQL/MariaDB or PostgreSQL, you can point Keilbot at it instead.

## Planned targets

Keilbot will run as a service that is on around the clock and refreshes your listings by itself. The planned machines are (R-6; the stack that makes this possible is decided in Q-001):

| Machine | Typical case | Notes |
|---|---|---|
| Raspberry Pi with Linux | cheap, sits in the fraternity house | needs a reliable power supply and network; steps will come |
| Linux server | a member or the fraternity already has one | steps will come |
| Windows computer | the house PC that is on anyway | must start the service again after updates and reboots; steps will come |
| Cloud instance | the fraternity rents a small virtual server or managed container host (including Amazon ECS) it controls | the fraternity is responsible for that host; the Debian container image is Amazon ECS ready (Fargate and EC2, non-root, health check, `stdout`/`stderr` logs, D-027, R-45) with no AWS lock-in; steps will come |

Each fraternity runs its own copy. Applicants' data stays on that machine (`AGENTS.md`, principle 2).

## What you will need

- A machine from the table that can stay on, with a container runtime.
- Optional: a MySQL/MariaDB or PostgreSQL database, if you do not want the built-in SQLite.
- The fraternity's accounts on the listing sites you use (for example WG-Gesucht or ImmoScout24). Keilbot will keep the login data in the machine's secret store, never in a plain file.
- Someone who looks after the machine, ideally not only the Keilwart, because the role changes hands (`KEILWART.md`, K6).

## Help

- Something unclear or missing: open a "Question" or "Requirement" issue.
- Something broken: open a "Bug report" issue. Use invented example data, never a real application or password.
