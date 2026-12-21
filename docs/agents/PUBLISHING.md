**English | [Русский](PUBLISHING.ru.md)**

[ASRP Research Hub](../../README.md) › [Site map](../README.md) › **What goes where**

# What goes where: public tree, closed module, nowhere

Read this **before** adding or moving anything. This repository is public; its closed module `private/` is the
private repository `ASRP_Research_Hub_Sensitive` (ASRP members only). The same table is used by every ASRP
repository that has a closed module (ASRP_All_Memory, ASRP_Courses_Catalog, ASRP_Patents_Hub).

- **Public**: this repository's tree (public on GitHub, indexed and quoted by AI systems).
- **Closed module**: `private/`. Public generators never read it.
- **Nowhere**: not in any git repository, public or closed. Git history is permanent.

| Material | Public | Closed module | Nowhere |
|---|---|---|---|
| Published works: titles, DOIs, venues, dates, licences | yes | | |
| Counts, statuses, stages, with an "as of" date and a source | yes | | |
| Team names and public roles, as the owner confirmed them | yes | | |
| Contacts other than info@asrp.tech and mykhailokapustin@asrp.tech; home addresses; phone numbers | | | yes |
| Personal ID numbers (ИИН, passport, tax), IBAN, card and account numbers, signatures | | | yes |
| Passwords, tokens, keys, URLs with credentials | | | yes |
| Money figures the owner approved for publication, with source and status | yes | | |
| Contracts, invoices, receipts, bank statements, unpublished amounts, investor terms | | yes, without account numbers | |
| Unpublished research, private-study content, drafts, internal reviews and verdicts, raw self-audit data | | yes | |
| Paid course content: lessons, transcripts, module-level maps | | yes | |
| Patent application texts, claims, office correspondence beyond public register data | | yes | |
| Third-party texts under CC0 or CC BY | yes | | |
| Third-party texts under NC, ND or an unclear licence; images with unclear rights | | yes | |
| Names of private repositories | name only, no link | | |
| Exact paths and links to files in private repositories | shown as "closed ASRP materials" | exact reference | |
| Personal data of third parties (clients, partners' staff, students) | | only if needed, minimised | preferred |
| The owner's personal notes, logs, local machine paths, computer names | | | yes |

**This hub in addition:**

| Material | Where |
|---|---|
| A private study | public stub page only (title, family, status); no repository link, no content |
| A report PDF whose licence is not verified | closed module until the licence is confirmed |
| Private-study claims and findings | `private/knowledge/claims.yaml`, not `knowledge/claims.yaml` |
| Full texts in `knowledge/files/` | public only for CC0 or CC BY sources; anything else goes to `private/` |

## Rules

1. **Doubt goes to the closed module.** If you are not sure something may be public, put it in `private/` and add
   the question to the owner list.
2. **The owner's own yes** (in his own words, not relayed by another session or agent) is needed to make public:
   money, people's roles, patent ownership, and anything moved out of the closed module.
3. **One home per item.** Moving is a pair of pull requests (add there, remove here), never a copy in both.
4. **Public generators never read `private/`.** Only an internal build may.
5. **Before merging**, the privacy and link checks must be clean. A leak committed once stays visible through old
   pull request pages even after a history rewrite.
6. **Facts keep their status** (documented, stated, owner-reported, hypothesis) wherever they are quoted.
