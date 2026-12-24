# Private moves — material kept out of the public hub (ADR-0007 D9, D10)

This PR (knowledge integration, supersedes #11, #13, #14, #15) leaves the items below out of the public hub. A
follow-up PR in the closed module `ASRP_Research_Hub_Sensitive` (mounted at `private/`) adds them at the target
path. Records in `knowledge/sources.yaml` already point to the target path; it resolves once `private/` is checked out.

| Path in #11/#14 | Target in the closed module | Reason |
|---|---|---|
| `knowledge/files/d-agostino-2012-dreaming-brain-mind/paper.txt` | `knowledge/files/d-agostino-2012-dreaming-brain-mind/paper.txt` | CC-BY-NC (non-commercial) — not CC0/CC-BY |
| `knowledge/files/dmochowski-2012-correlated-components-ongoing/paper.txt` | `knowledge/files/dmochowski-2012-correlated-components-ongoing/paper.txt` | CC-BY-NC (non-commercial) — not CC0/CC-BY |
| `knowledge/files/dumas-2012-does-brain-know/paper.txt` | `knowledge/files/dumas-2012-does-brain-know/paper.txt` | CC-BY-NC (non-commercial) — not CC0/CC-BY; also an author e-mail left by the scrubber |
| `knowledge/files/jennings-2020-can-nutrition-support/paper.txt` | `knowledge/files/jennings-2020-can-nutrition-support/paper.txt` | CC-BY-NC (non-commercial), BMJ download stamp on every page — not CC0/CC-BY |
| `knowledge/files/segman-2022-everything-timelessly-connected/paper.txt` | `knowledge/files/segman-2022-everything-timelessly-connected/paper.txt` | CC-BY-NC (non-commercial) — not CC0/CC-BY |
| `knowledge/files/vigh-1998-comparative-histology-pineal/paper.txt` | `knowledge/files/vigh-1998-comparative-histology-pineal/paper.txt` | CC-BY-NC-ND on a repository preprint only; the stored text is a 5 KB fragment of the publisher version with no licence statement |
| `knowledge/files/yoo-2023-motion-prediction-using/paper.txt` | `knowledge/files/yoo-2023-motion-prediction-using/paper.txt` | CC-BY-NC (3.0 per Crossref, 4.0 per PDF) — not CC0/CC-BY |
| `knowledge/files/banchenko-2020-neural-networks-their/paper.txt` | — (discarded) | Wrong paper: the title search matched Luo et al., MDPI Mathematics 2025 (DOI 10.3390/math14010039), not the cited Banchenko & Petrov work. The source record was reset (DOI, file, licence unknown). |
| `knowledge/claims.yaml` — 77 of 85 claims | `knowledge/claims.yaml` | Each has at least one member finding in a non-public study (65 mixed, 12 only non-public). The public file keeps the 8 claims whose members are all public. The views read `private/knowledge/claims.yaml` only when `hub_public: false`. |
| `knowledge/runs/run-research-hub-0703.yaml` — `notes` (kept/dropped claim id list) | `knowledge/runs/run-research-hub-0703.yaml` | The claim ids are descriptive and name claims of non-public studies (one carries a patent application number). The public copy keeps the counts. |
| `knowledge/findings.yaml` — 76 cross-links to findings of non-public studies in `verification.notes` | (original text) | Finding ids of non-public studies are descriptive sentences; the notes say `closed`; each link stands in `knowledge/grounds.yaml` (`edges`) as `target: closed` with a random key, and its address is kept under that key in the closed module (ADR-0018 D5). |
| `docs/knowledge/state.json`, `changes.md` (built with `hub_public: false`) | — (not needed) | Rebuilt from scratch with `hub_public: true`; the old change feed listed ids of non-public findings. |
| `docs/knowledge/graph/knowledge-graph.html`, `knowledge_kumu.json` | — (not committed) | Generated output; rebuilt on demand (`tools/build_knowledge_graph.py`), only `summary.json` is committed. |

Owner decisions of 2026-12-19 applied: `knowledge/files/banchenko-lucid-dreaming-induction/` stays as is (CC BY);
the BCI review stays as is; no pseudonymisation of participants.
The four CC-BY texts leong-2023, lu-2023, reimann-2017 and renvall-2020 stay public with the
corresponding-author e-mails kept as published; author telephone numbers were removed from the stored texts. Study repositories are not cleaned and their
visibility is not changed.
