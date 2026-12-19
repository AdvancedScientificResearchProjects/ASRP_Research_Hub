**English | [Русский](PHONE_CHECK.ru.md)**

[ASRP Research Hub](../README.md) › [Site map](README.md) › **Checking on a phone**

# Checking on a phone: what to open and what to look at

The automated checks (`python3 -m unittest discover -s tests`) look at the files, not at a screen. This page is a short
list for a person with a phone in hand. It takes about 10 minutes.

## Where to look

1. The phone's browser, github.com.
2. The GitHub app.

In each, the light and the dark theme.

## What to open

1. [`README.md`](../README.md) — the landing page with the banner.
2. [`docs/studies/README.md`](studies/README.md) — the study map and the studies registry table.
3. [`docs/streams/README.md`](streams/README.md) — the streams diagram; one study page and one publication page.
4. The same pages in Russian (`*.ru.md`).

## What to look at

- **Figures.** The banner, the study map and the streams diagram open in their portrait variant (one column, large
  text), not as a shrunken desktop picture. Nothing is cut off at the edges.
- **Figure description.** The folded "Figure description" line under each figure opens on a tap and lists what the
  figure shows: every study with its visibility and patent number, every stream with its status.
- **Page width.** The page itself never scrolls sideways.
- **Registry tables.** The studies and the families index tables show the row number on the left and the rest of the row
  stacked in one cell, in the same order as the column names in the header. They fit the screen with no sideways
  scroll.
- **Long names.** Long repository names in the fact sheets of study and patent pages wrap inside the cell.
- **Links.** The "Start here" table of the README leads to the index pages; every generated page opens with the section bar (one label per section; it wraps between labels onto two or three lines, never inside a label, and the page does not scroll sideways) and breadcrumbs, and ends with previous/next links and "Back to top · ASRP Research Hub · Site map".

## Known in advance

- The folder tree under "Structure" is a code block; it scrolls sideways on a phone.
- The team table of the README keeps its three columns, as on a desktop screen; fact sheets have two columns. On a phone the wider of them scroll sideways inside their own box; the page does not move. This
  is allowed by `ASRP_VISUAL_STANDARD.md` section 7 (a wide table may scroll in its own contained box).
- On a desktop screen the pages show the original wide figures; the portrait variants appear only below 600 px.
- The desktop banner and streams figure are animated; their portrait variants are static.

## For maintainers

- Figures are generated: `python3 tools/build_visuals.py` (banner, streams, icons) and `python3 tools/build_hub_figures.py`
  (study map, outputs by family, timeline, family and study headers) write both the desktop figure `NAME.<lang>.svg`
  and its portrait twin `NAME-mobile.<lang>.svg`. Never edit the SVGs by hand.
- `python3 tools/mobile_pictures.py` wraps every figure that has a twin in `<picture>` and writes the folded figure
  description; `--check` fails if a page is out of date.
- A new row of a registry table keeps its two-cell form. A name or path with no break point that would not fit a
  390 px column gets zero-width spaces written as `&#8203;` (after each `_` of a repository name, after each `/` of a
  path inside `<code>`). Not `<wbr>`: GitHub strips it from the page. `tests/test_mobile.py` estimates every
  unbreakable run of the stacked tables (README, studies and families indexes) and fails if one is too wide.
- A new table with three or more columns has to be either stacked or declared in `SCROLLING_TABLES` in
  `tests/test_mobile.py` and listed above under "Known in advance".

## How to report a problem

A screenshot and three facts: the page, the way of viewing (browser or app), the theme.
