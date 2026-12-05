# Vision: what Keilbot is for

The owner's product description (project thread, 2026-12-05), rephrased. The direction is the owner's decision (D-007); the detailed requirements below are recorded in [`REQUIREMENTS.md`](REQUIREMENTS.md) once the owner accepts them (`AGENTS.md`, "Start here").

## Who it is for

The **Keilwart** of a student fraternity (Studentenverbindung), or whoever in the fraternity lets the rooms of its house. What that person does differs from fraternity to fraternity; [`KEILWART.md`](KEILWART.md) holds the common core and the variations.

A fraternity house usually has several rooms, often free at the same time around the start of a semester. The Keilwart lists them on one or more listing sites, keeps the listings visible, and works through the applications that come in. Today that means logging in to every site, refreshing each listing by hand and keeping track of applications in several inboxes.

## What Keilbot does

1. **One overview, in the browser.** Keilbot has a web GUI (D-006): the Keilwart opens it in a browser on a phone or computer and sees every listing of the house and every application for each listing in one view (R-4).
2. **Listings stay up to date by themselves.** A service that runs around the clock refreshes or reposts the listings on the schedule the Keilwart sets and collects new applications (R-5).
3. **On the fraternity's own machine.** The service runs on a Raspberry Pi with Linux, a normal Linux server, a Windows computer, or a cloud instance the fraternity rents and controls. Each fraternity runs its own copy (R-6).
4. **Any listing site.** Every fraternity uses different sites: WG-Gesucht, ImmoScout24, or sites nobody has thought of yet. Each site is a replaceable part (an adapter), so new ones can be added without touching the rest (R-7).
5. **Later: sign-in per fraternity.** A later version adds accounts with username and password, so several people of one fraternity can use the same installation; one installation per fraternity (R-8, D-017).
6. **Android app, after the first full release.** An app controls the same features as the web GUI, through the same interface (D-010).
7. **Per-country support.** Keilbot comes in each country's language and fits how fraternities there recruit new members: in Germany through room listings, elsewhere as people from that country describe it. Germany first, then Chile, then Eastern Europe, then America (R-11).
8. **Erasmus exchange.** Houses can offer rooms to incoming exchange students who are members of a fraternity in their home country (R-12).
9. **Handing over the role** whenever the office changes hands (R-9; the AI's suggestion, accepted by the owner).
10. **AI native.** The Keilwart can ask their own AI assistant what the listings are doing, who applied and whom to reply to, through an MCP server that is off by default (R-17, D-016).

11. **Proposed: a fraternity directory with a map, and Keilbot as a listing site of its own.** People who are looking for a fraternity see on a map which fraternities exist and filter them by what matters to them: who can join (men only, women only, everyone), fencing, a required religion, playing an instrument, and more. Fraternities add and maintain their own profile from their installation; free rooms appear there and people apply through Keilbot. The owner gave this direction on 2026-12-05; the details are drafts until he accepts them: #19 (directory and map), #20 (filters), #21 (Keilbot as a listing site), #22 (how the directory runs). The owner decided (D-018): an optional central directory server that holds only what fraternities publish and passes applications on without keeping them; whoever runs a directory server is responsible for its content. It is built by outside contributors, not by the maintainer's team, once code opens (path 3).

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
