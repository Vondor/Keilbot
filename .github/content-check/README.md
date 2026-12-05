# Content check

Keeps racism, sexism, antisemitism, homophobia, transphobia, ableism, harassment, violent extremism and discriminatory screening logic out of Keilbot, and keeps the project out of politics (AGENTS.md principle 1, hard rules 1, 11 and 12; decision D-004). Workflow: `.github/workflows/content-check.yml`.

Note: `blocked-terms.txt` and the tests list abusive words on purpose, so that the check can find them. The check skips this directory.

## What runs

| Job | When | What it does | Blocks? |
|---|---|---|---|
| **Content check** | every pull request, every push to `main` | Self-test, then reads only the lines a pull request adds (on `main`: every file). Fails on abusive wording in English or German anywhere, and on identifiers in source code that name a protected characteristic (origin, gender, religion or belief, disability, age, sexual identity) or an obvious stand-in (native language, birth date). | yes |
| **Content check (issue and PR text)** | issue or pull request opened or edited, every comment | Checks the title, description or comment for abusive wording. On a hit it fails and adds the label `needs-moderation`; it posts no comment and deletes nothing. The maintainer decides. | flags only |
| **Content review (AI, optional)** | pull request opened or updated, only if the secret `ANTHROPIC_API_KEY` exists | Claude reads the title, description and diff and comments on subtler cases: stereotypes, demeaning jokes, proxies such as postcode for origin, automatic rejection, extremism, and political advocacy of any direction. | no, advisory |

The word lists come from the base branch, so a pull request cannot switch off the check that reviews it; a change to the lists takes effect after it is merged. A pull request that edits this directory or the workflow gets a warning to review those files by hand.

## A false positive

The lists hold only words whose ordinary use is abusive, and the code check skips Markdown, `docs/` and comment lines; still, a legitimate line can be caught (a history note, code that deletes a protected field, a test that proves one is ignored). Then:

- add `content-check: allow <reason>` on the same line; the reviewer sees the reason in the diff, or
- say so in the pull request; the maintainer's agent team checks it, and a word that keeps catching ordinary text is removed from the list.

Issue and pull request text cannot be allowed this way. If you quote abuse you received in order to report it, the `needs-moderation` label only asks the maintainer to look; nothing is hidden.

## Changing the lists

`blocked-terms.txt` and `protected-traits.txt` hold one rule per line, `<category> <regular expression>`; the header of each file explains the normalisation (lower case, umlauts as `ae`, `oe`, `ue`, `ss`; digits and symbols also read as letters). Add a test for every new rule, including a harmless word it must not catch, then run:

```
python3 -m unittest discover -s .github/content-check
python3 .github/content-check/check_terms.py files --repo .
```

## Politics

Keilbot takes no political side. Political advocacy of any direction (for or against a party, movement or ideology, left or right, feminist or anti-feminist alike) is off-topic in code, docs, issues and pull requests. The word lists block only violent extremism (slogans of banned organisations, calls for violence against a group), the same way for every direction; political opinions themselves are judged by the optional AI review, which flags them as off-topic with one standard for every side, and by the maintainer. Equal treatment of applicants regardless of gender, origin, religion, disability, age or sexual identity is required by law (AGG) and by AGENTS.md; it is not a political position, and the checks for it stay.

## The AI review

- **Off by default.** The maintainer turns it on by adding the repository secret `ANTHROPIC_API_KEY` (Settings, Secrets and variables, Actions). The repository variable `CONTENT_REVIEW_MODEL` overrides the model (default `claude-opus-5-5`).
- **Cost:** paid per use of the API. At the default model's list price of 4 US dollars per million input tokens and 20 per million output tokens, a typical pull request (a few thousand lines of diff) costs a few US cents; the diff is cut at about 100,000 tokens, which caps one review at roughly half a US dollar.
- **Safety:** it runs on `pull_request_target` with the default branch's code, so fork pull requests are reviewed too, but the pull request's code is never checked out or run; the diff is sent to the model as untrusted data. It has `pull-requests: write` only to post its one comment, and it never fails the build, because a model can be wrong in both directions and the text it reads can try to mislead it.
- **Data:** the pull request's title, description and diff go to Anthropic's API. They are public already; no applicant data is ever in this repository (AGENTS.md 3.1 rule 1).
