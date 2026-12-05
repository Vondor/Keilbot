# Vision: what Keilbot is for

The owner's product description (project thread, 2026-12-05), rephrased. The direction is the owner's decision (D-007); the detailed requirements below are drafts in issues until the owner accepts each one (`AGENTS.md`, "Start here").

## Who it is for

The **Keilwart** of a student fraternity (Studentenverbindung), or whoever in the fraternity lets the rooms of its house. What that person does differs from fraternity to fraternity; [`KEILWART.md`](KEILWART.md) holds the common core and the variations.

A fraternity house usually has several rooms, often free at the same time around the start of a semester. The Keilwart lists them on one or more listing sites, keeps the listings visible, and works through the applications that come in. Today that means logging in to every site, refreshing each listing by hand and keeping track of applications in several inboxes.

## What Keilbot does

1. **One overview, in the browser.** Keilbot has a web GUI (D-006): the Keilwart opens it in a browser on a phone or computer and sees every listing of the house and every application for each listing in one view (draft #4).
2. **Listings stay up to date by themselves.** A service that runs around the clock refreshes or reposts the listings on the schedule the Keilwart sets and collects new applications (draft #5).
3. **On the fraternity's own machine.** The service runs on a Raspberry Pi with Linux, a normal Linux server, a Windows computer, or a cloud instance the fraternity rents and controls. Each fraternity runs its own copy (draft #6).
4. **Any listing site.** Every fraternity uses different sites: WG-Gesucht, ImmoScout24, or sites nobody has thought of yet. Each site is a replaceable part (an adapter), so new ones can be added without touching the rest (draft #7).
5. **Later: sign-in per fraternity.** A later version adds accounts with username and password, so several people of one fraternity can use the same installation (draft #8).
6. **Android app, after the first full release.** An app controls the same features as the web GUI, through the same interface (D-010).
7. **Per-country support.** Fraternities search locally, so Keilbot comes in each country's language, with its listing sites and local rules: Germany first, then Chile, then Eastern Europe, then America (draft #11).
8. **Erasmus exchange.** Houses can offer rooms to exchange students and members can apply for a room in a fraternity house abroad (draft #12).
9. **Handing over the role** when the Keilwart changes (draft #9; the AI's suggestion, not in the owner's description).

Fraternities differ: men only, women only or mixed; religious, political or neither. Every kind is legitimate, and each installation states its own membership criteria openly (D-005).

The Keilwart always decides whom to invite and whom to give a room. Keilbot prepares; it never decides about an applicant (`AGENTS.md`, principle 1 and rules 11 and 12).

## Who works on it

Keilbot is open. People take one of three paths, described at the top of [`AGENTS.md`](../AGENTS.md):

1. **Install and run** it for their own fraternity ([`INSTALL.md`](INSTALL.md)).
2. **Shape it**: requirements, definitions (above all the Keilwart role), proposals, questions and bugs, as issues.
3. **Contribute code**, through an AI agent that follows `AGENTS.md` (D-008).

The owner decides what is accepted (D-003).

## Open points

- Stack and packaging for the four platforms: Q-001.
- One installation per fraternity with several users, as opposed to a hosted service: Q-007.
