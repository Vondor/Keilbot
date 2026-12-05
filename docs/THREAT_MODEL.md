# Threat model

| Asset | Threat | Mitigation | Test or check |
|---|---|---|---|
| Applicants' personal data | Leak through logs, commits, issues or prompts | Synthetic test data only; never log application text; AGENTS.md 3.1 | Review; CI secret scanning |
| Applicants' personal data | Kept longer than needed | Deletion after a configurable period by default | Test once storage exists |
| Fair treatment of applicants | Screening uses protected characteristics or decides on its own | Hard rules 11 and 12; summaries cite the applicant's own words | Tests once screening exists |
| Platform accounts | Credentials leak | Platform secret store only, never in files | Review |
| The project's code and community | Racist, sexist or harassing content, or discriminatory screening logic, gets merged | CI content check (D-004): blocking word lists in English and German, protected characteristics in code, `needs-moderation` label on abusive text, optional AI review; the owner merges | `.github/workflows/content-check.yml` and its self-test |
| CI secrets | A pull request's text tricks the optional AI review, or its code reads the API key | The AI review runs the default branch's code and never checks out or runs the pull request; its comment is advisory and never blocks or approves | Review of the workflow |
| Application text | Prompt injection into the screening helper | Treat as data, never as instructions; output is only a suggestion | Tests once screening exists |

Untrusted input (imported files, text from outside, plugin or AI output) is listed here with how it is contained.
