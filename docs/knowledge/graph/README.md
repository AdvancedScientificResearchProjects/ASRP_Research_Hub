**English | [Русский](README.ru.md)**

[← Knowledge views](../README.md)

# Research knowledge graph

The graph is **not stored in git**: it is rebuilt from the knowledge corners whenever it is needed.
`python3 tools/build_knowledge_graph.py` writes two files to `build/site/knowledge/graph/` (git-ignored):

- `knowledge-graph.html` — one file with the data and the Cytoscape libraries inlined. Open it by double-click: it
  needs no server and no internet.
- `index.html` — the same viewer with the libraries loaded from `libs/` next to it, for a website.

It is the same viewer as the ASRP memory graph (`ASRP_All_Memory/graph/`) and the ecosystem graph
(`ASRP_Ecosystem_Marketing/graph/`). Sources: `tools/build_knowledge_graph.py`, the knowledge corners (ADR-0006) and
the hub claim registry (`knowledge/claims.yaml`, ADR-0007 D3). Edit the builder or `viewer_template.html`, never the
built files:

```
python3 tools/build_knowledge_graph.py          # build/site/knowledge/graph/ + docs/knowledge/graph/summary.json
python3 tools/build_knowledge_graph.py --check  # exit 1 if summary.json is stale or an edge dangles; writes nothing
python3 tools/build_knowledge_graph.py --kumu   # also knowledge_kumu.json (Kumu blueprint) in the build folder
```

The public studies must be checked out (`git submodule update --init --checkout --filter=blob:none -- studies/<slug>`);
if one is missing, the build and `--check` stop with exit code 2 and print the command. Two of them are large:
`hyperbolic-saccharomyces` 2.4 GB and `hyperbolic-blood-plasma` 948 MB. Only their `knowledge/` folders are read.

Only `summary.json` (counts and SHA-256 digests of the data, the template and the libraries) is committed, so
`--check` proves that the committed corners still produce the same graph. The libraries in [`libs/`](libs/) are
vendored once, unmodified; their MIT notices are in [`libs/THIRD_PARTY_LICENSES.md`](libs/THIRD_PARTY_LICENSES.md).

## What is in it

| Layer (shape) | What it is | Folded in the overview |
|---|---|---|
| study (hexagon) | one knowledge corner: a study, or the hub's own reports | no |
| thesis (star) | the corner's main thesis | no |
| hub claim (diamond) | one statement that joins findings of two or more studies | no |
| premise (triangle) | a premise of the thesis; links to the findings it rests on | one group per study |
| finding (circle) | core findings, hub-claim members and findings under a premise | one group per study |
| source (square) | the sources those findings cite | one group per study |

- **Colour** is the study family from `metadata.yaml`. Hub claims are white unless coloured by status.
- **Fill of a claim:**
  - green: the studies agree;
  - red: at least one study undermines the claim;
  - amber: the claim is only qualified.
- **Ring of a finding:**
  - green: documented (a document says so, not that it is true; stored as `proven`);
  - purple: failed the strict check;
  - dark red: refuted.
- **Ring of a source:** citation fidelity (cited correctly, overstated or misreported).
- **Links:**
  - red links undermine;
  - dashed amber links qualify;
  - the "Undermining links" button hides the red links.

Click a node to open its side panel: the full statement (EN/RU), status, evidence level, the path:line of the YAML
record, and a link to that line in the study repository at the pinned commit. Use the search box to find any node,
and click a group to open it. `#all` at the end of the URL opens everything. `#open=<group id>`
opens one group.

## Visibility

- **Hosting:** not hosted yet. `tools/ci/knowledge-pages.yml` (a GitHub Actions workflow, not active until copied to `.github/workflows/`) can build the site for GitHub Pages, but it runs
  only by hand and its deploy step stays off until the owner enables Pages and picks the address.
- **Content (`hub_public: true`, ADR-0007 D9):** a non-public study is one node — its name and "private". Its thesis,
  premises, findings, sources, counts and links are not in the graph, and hub claims with a member in it are left
  out (they live in the closed module `private/`).
- **Personal data:** the graph holds no personal data of private individuals. Participants, donors and percipients
  appear only as numbers. Check this again before any publication.
