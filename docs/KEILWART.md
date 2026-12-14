# The Keilwart role

Keilbot is built for the person in a student fraternity who lets the rooms of the fraternity house. Many fraternities call this person the **Keilwart**, but every fraternity understands the role a little differently: what the Keilwart does, what they decide alone, and what is decided by others. This file holds:

1. the **common core** Keilbot can rely on everywhere,
2. the **variations** that are known, and
3. how to **add your fraternity's variation**.

**Status: draft.** The common core and the variations below were drafted by Claude Code (Claude Opus 5.5) from the owner's product description (D-007). Each point becomes binding only when the owner accepts it through a "Definition" issue (`AGENTS.md`, "Start here"). Until then, design work treats them as assumptions to check, not as rules.

## 1. Common core (draft)

What Keilbot assumes the user, called "Keilwart" here, does in every fraternity:

| # | The Keilwart … | What Keilbot needs from them |
|---|---|---|
| K1 | publishes the house's free rooms as listings on one or more listing sites | access to the fraternity's accounts on those sites, set up once |
| K2 | keeps the listings visible and correct (rent, dates, room details) | the listing text and the update schedule; Keilbot never changes rent, dates or conditions by itself (`AGENTS.md` section 5) |
| K3 | receives applications and answers them | nothing extra: Keilbot collects them from the sites into one overview |
| K4 | decides, or prepares the decision, whom to invite and whom to offer a room | the final say on every step that affects an applicant; Keilbot only suggests (`AGENTS.md` rules 8 and 11) |
| K5 | handles applicants' personal data with care and deletes it when the vacancy is filled | a deletion period they can set (`AGENTS.md` rule 13) |
| K6 | holds the role for a limited time and hands it over to a successor | a way to hand over listings and site access (R-9) |

## 2. Known variations (draft)

Fill these in as fraternities describe their practice. Describe a variation, never a named fraternity or person (`AGENTS.md` 7.3).

| Area | Variations seen or expected | What it means for Keilbot |
|---|---|---|
| Who lets the rooms | the Keilwart; a separate house warden (Hauswart); the alumni association or house association that owns the house; a committee | the user role must not be tied to one title; the word shown in the app may need to be configurable |
| Holders | one person; several people sharing the office at the same time | each holder signs in separately with equal rights, and every action shows who did it (R-49) |
| Who decides on a tenant | the Keilwart alone; the Keilwart with the chair; the members' meeting (Convent); the house association | Keilbot may need to share a shortlist with others before an invitation is sent |
| Who may rent | anyone; students only; members and prospective members only; men only, women only or mixed; members of a denomination; other criteria set by the fraternity | every kind of fraternity is legitimate (D-005): the installation declares its membership criteria openly, listings show them, and the Keilwart decides. Nothing beyond the declared criteria may use a protected characteristic (`AGENTS.md` principle 1, rule 12) |
| Kind of fraternity | men only, women only, mixed; religious, political, or neither | part of the declared membership criteria (D-005) |
| Term of office | one semester; one year; open-ended | handover matters most for short terms (K6) |
| Link to recruitment | the Keilwart also recruits new members ("keilen") and the room is part of that; or renting is separate from recruitment | affects how listings are worded and who reads applications |
| Country | Germany recruits through room listings; other countries may recruit differently (R-11) | people from other countries are asked to describe how they recruit, in their language |
| Listing sites | one site; several; the university's housing board; the fraternity's own website; the fraternity's social media account | site adapters (R-7); social media channels publish only (R-48) |
| Machines | a Raspberry Pi in the house; a member's server; the fraternity's Windows PC; a rented cloud instance | platform targets (R-6, Q-001) |

## 3. Add your fraternity's variation

Every variation starts as an issue, never as a pull request to this file; it is added here only after the owner accepted the issue (D-019). The easiest way: tell your AI agent what your role requires, what is hard and what you forget, and let it fill in the issue form **"Keilwart role"** (`AGENTS.md`, "Keilwart: tell us what your role needs"). Or do it by hand:

1. Open a **"Definition"** issue. As the term, write `Keilwart` (or the role your fraternity uses), and describe in plain words what that person does in your fraternity, using the areas in the table above.
2. Do not name your fraternity, its house, its members or applicants. Describe the practice, not who follows it.
3. If your variation needs Keilbot to do something new, also open a **"Requirement"** issue and link the two.
4. The owner decides. An accepted variation is added to section 2 with its issue number; an accepted change to the common core is added to section 1.
