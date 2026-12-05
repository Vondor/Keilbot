# Glossary

**Every AI agent reads this file before working on Keilbot** (owner, D-021). Many words of the fraternity scene are unknown to AI models; section 2 explains them.

## 1. Product terms

Plain-language term map: the word users see, the internal term, and a one-line explanation. Every user-facing feature keeps this current.

To propose a new term or a change, open a "Definition" issue (`AGENTS.md`, "Start here"). An entry is added here only after the owner accepted it; its source names the issue.

| Users see | Internal term | Meaning | Source |
|---|---|---|---|
| Anzeige | listing | A room offer the owner publishes on a platform. | setup (D-002) |
| Bewerbung | application | A person's message asking for the room, with what they wrote about themselves. | setup (D-002) |
| Keilwart | user | The person in a student fraternity who lets the rooms of the fraternity house; what the role covers differs per fraternity (`docs/KEILWART.md`). | owner, D-007 |
| Verbindung | fraternity | A student fraternity (Studentenverbindung) that owns or runs a house with rooms to let; each runs its own Keilbot. | owner, D-007 |
| Anzeigenportal | listing site | A website where listings are published, for example WG-Gesucht or ImmoScout24. | owner, D-007 |
| Zusammenfassung | screening summary | Keilbot's short, explainable summary of one application; a suggestion, never a decision. | setup (D-002) |

### Project language

**Duz-comment** is the Keilbot convention of addressing each reader as *du* in German project comments. For example, “Wie würdest du das lösen?”

## 2. Scene terms (Szenebegriffe)

Words of the student-fraternity scene that AI models often do not know or misread. German term first, English meaning. Usage differs between fraternities, umbrella organisations and regions; say where a word is used and keep each meaning neutral.

**Adding a term is a fast lane (owner, D-021):** an AI agent may open a pull request that adds or corrects rows here directly, without an issue first. Rules, checked by CI (`Glossary format`):
- one term per row, in alphabetical order, no duplicates;
- five columns, none empty: term, variants or abbreviations (or `-`), meaning in English, region or usage, added by (tool and model, or a person's chosen handle);
- no personal data, no names of real fraternities, houses or people, no links;
- the pull request touches only this section.

The seed list below was written by Claude (Opus 5.5) from general knowledge; corrections are welcome.

| Term | Variants | Meaning | Region or usage | Added by |
|---|---|---|---|---|
| Aktivitas | Aktive | The members who are currently studying and take part in the fraternity's life, as opposed to the alumni. | general | Claude (Opus 5.5), seed |
| Alter Herr | AH | An alumnus: a member who has finished studying and supports the fraternity, often financially. | general | Claude (Opus 5.5), seed |
| Altherrenverband | Altherrenschaft, AHV | The association of the alumni; it often owns the house and is the landlord of the rooms. | general | Claude (Opus 5.5), seed |
| Bude | Zimmer | A student's room, above all a room in the fraternity house; what Keilbot lets. | general, colloquial | Claude (Opus 5.5), seed |
| Bund | Verbindung | The fraternity seen as a lifelong community of its members. | general | Claude (Opus 5.5), seed |
| Bundesbruder | BB; Bundesschwester in women's fraternities | A fellow member of the same fraternity. | general | Claude (Opus 5.5), seed |
| Bursch | Bursche, Corpsbursch (Corps) | A full member, after the probation time as Fux. | general; the word differs by umbrella organisation | Claude (Opus 5.5), seed |
| Charge | Chargierter, Chargen | An office in the fraternity (for example Senior, Consenior, Fuxmajor, Schriftwart) and the person holding it, usually for one semester. | general | Claude (Opus 5.5), seed |
| Convent | CC, BC, AC | The members' meeting that decides the fraternity's matters; decisions are called Conventsbeschluss. | general; names of the meetings differ | Claude (Opus 5.5), seed |
| Couleur | Farben, Band und Mütze | The fraternity's colours, worn as a ribbon and cap; fraternities are farbentragend (wear them), farbenführend (show them only in the coat of arms) or nichtfarbentragend. | general | Claude (Opus 5.5), seed |
| Damenverbindung | Frauenverbindung | A fraternity for women only. | general | Claude (Opus 5.5), seed |
| Fux | Fuchs | A new member in the probation time before becoming a full member. | general | Claude (Opus 5.5), seed |
| Fuxmajor | FM | The office holder who looks after and teaches the new members (Füxe). | general | Claude (Opus 5.5), seed |
| Gemischte Verbindung | gemischt | A fraternity that accepts men and women. | general | Claude (Opus 5.5), seed |
| Inaktiver | inaktiv | A full member who still studies but no longer takes part in the active duties. | general | Claude (Opus 5.5), seed |
| Keilen | Keilung | Recruiting new members; in Germany often by offering a room in the house. | general | Claude (Opus 5.5), seed |
| Keilwart | - | The office holder in charge of recruiting new members; in many fraternities also the one who lets the house's rooms (docs/KEILWART.md). | general; the role differs per fraternity | Claude (Opus 5.5), seed |
| Kneipe | Kommers (formal, larger) | A formal evening gathering with songs and set rules. | general | Claude (Opus 5.5), seed |
| Korpo | Korporierter | A member of a student fraternity (Korporation). | colloquial | Claude (Opus 5.5), seed |
| Korporation | Studentenverbindung | A student fraternity; the umbrella word for all kinds. | general | Claude (Opus 5.5), seed |
| Lebensbund | Lebensbundprinzip | The principle that membership lasts for life, from student to alumnus. | general | Claude (Opus 5.5), seed |
| Mensur | schlagend, pflichtschlagend, fakultativ schlagend, nichtschlagend | Traditional fencing with sharp blades; fraternities differ in whether it is required, optional or not done at all. | general | Claude (Opus 5.5), seed |
| Semester | SoSe, WiSe | Summer or winter term; many offices change and many rooms become free at the start of a semester. | Germany, Austria, Switzerland | Claude (Opus 5.5), seed |
| Verbindungshaus | Haus, Korporationshaus | The house the fraternity owns or uses, with rooms that are let to members and students. | general | Claude (Opus 5.5), seed |
