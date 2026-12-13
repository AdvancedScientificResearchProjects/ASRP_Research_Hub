# Checking on a phone: what to open and what to look at

**English | [Русская версия](PHONE_CHECK.ru.md)**

The automated checks (`python3 -m unittest discover -s tests`) look at the files, not at a screen. This page is a short
list for a person with a phone in hand. It takes about 10 minutes.

## Where to look

1. The phone's browser, github.com.
2. The GitHub app.

In each, the light and the dark theme.

## What to open

1. [`README.md`](../README.md) — three figures and the registry tables.
2. [`README.ru.md`](../README.ru.md) — the same in Russian.

## What to look at

- **Figures.** The banner, the study map and the streams diagram open in their portrait variant (one column, large
  text), not as a shrunken desktop picture. Nothing is cut off at the edges.
- **Figure description.** The folded "Figure description" line under each figure opens on a tap and lists what the
  figure shows: every study with its visibility and patent number, every stream with its status.
- **Tables.** None runs off the right edge. The registry tables show the row number on the left and the rest of the
  row stacked in one cell, in the same order as the column names in the header.
- **Long names.** Long repository names and paths in the registry tables wrap inside the cell.
- **Links.** The navigation table at the top leads to its sections.

## Known in advance

- The folder tree under "Structure" is a code block; it scrolls sideways on a phone.
- On a desktop screen the pages show the original wide figures; the portrait variants appear only below 600 px.
- The desktop banner and streams figure are animated; their portrait variants are static.

## For maintainers

- Figures are generated: `python3 tools/build_visuals.py` writes both the desktop figure `NAME.<lang>.svg` and its
  portrait twin `NAME-mobile.<lang>.svg`. Never edit the SVGs by hand.
- `python3 tools/mobile_pictures.py` wraps every figure that has a twin in `<picture>` and writes the folded figure
  description; `--check` fails if a page is out of date.
- A new table row keeps the two-cell form of its table. A name that is longer than a phone column gets invisible
  `<wbr>` break points.

## How to report a problem

A screenshot and three facts: the page, the way of viewing (browser or app), the theme.
