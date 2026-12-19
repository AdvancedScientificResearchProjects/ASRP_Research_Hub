"""Phone layout: every figure a page shows has a portrait twin, pages offer it, and the page tables fit a narrow screen.

Run:  python3 -m unittest discover -s tests -v
"""
import glob
import html
import os
import re
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import mobile_pictures  # noqa: E402

VISUALS = os.path.join(ROOT, "docs", "assets", "visuals")


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def shown_figures():
    """Basenames of the SVG figures the reader-facing pages show (icons excluded: decorative, alt="")."""
    shown = set()
    for page in mobile_pictures.pages():
        for src in re.findall(r'(?:!\[[^\]]*\]\(|<img\b[^>]*\bsrc=")([\w./-]+\.svg)', read(page)):
            if "/icons/" not in src:
                shown.add(src)
    return shown


def svg_text(raw):
    return " ".join(html.unescape(t) for t in re.findall(r"<text\b[^>]*>([^<]*)</text>", raw))


class MobileTest(unittest.TestCase):
    def test_generator_output_is_current(self):
        r = subprocess.run([sys.executable, os.path.join(ROOT, "tools/build_visuals.py"), "--check"],
                           capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(r.returncode, 0, r.stdout[-3000:] + r.stderr[-2000:])

    def test_every_shown_figure_has_a_phone_twin(self):
        shown = shown_figures()
        self.assertTrue(shown)
        for src in sorted(shown):
            self.assertTrue(os.path.isfile(os.path.join(ROOT, mobile_pictures.twin(src))), "no phone twin for " + src)
        for svg in glob.glob(os.path.join(VISUALS, "*-mobile.*.svg")):
            self.assertTrue(os.path.isfile(svg.replace("-mobile", "")), "twin without a desktop figure: " + svg)

    def test_twins_exist_in_both_languages(self):
        stems = {re.sub(r"\.(en|ru)\.svg$", "", os.path.basename(p)) for p in glob.glob(os.path.join(VISUALS, "*-mobile.*.svg"))}
        for stem in stems:
            for lang in ("en", "ru"):
                self.assertTrue(os.path.isfile(os.path.join(VISUALS, f"{stem}.{lang}.svg")), f"{stem}.{lang}.svg")

    def test_twins_are_portrait_static_and_readable(self):
        for svg in sorted(glob.glob(os.path.join(VISUALS, "*-mobile.*.svg"))):
            raw = read(svg)
            w, h = map(float, re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', raw).groups())
            name = os.path.basename(svg)
            self.assertLessEqual(w, 480, name)
            self.assertGreater(h, w, name + " is not portrait")
            sizes = [float(x) for x in re.findall(r'font-size="([0-9.]+)"', raw)]
            # 14 units at 440 wide is 12.4 px on a 390 px screen
            self.assertGreaterEqual(min(sizes) * 390 / w, 12, name + " has text below 12 px at 390 px")
            self.assertNotIn("<animate", raw, name + " is animated")

    def test_study_map_twin_carries_every_study_and_patent(self):
        import yaml
        meta = yaml.safe_load(read(os.path.join(ROOT, "metadata.yaml")))
        import build_visuals as bv
        for li, lang in enumerate(("en", "ru")):
            text = svg_text(read(os.path.join(VISUALS, f"study-map-mobile.{lang}.svg")))
            for s in meta["studies"]:
                self.assertIn(bv.NAMES[s["slug"]][li].split()[0], text, s["slug"])
                if s.get("patent"):
                    self.assertIn(s["patent"].split()[-1], text, s["patent"])
            desc = mobile_pictures.svg_desc(os.path.join(VISUALS, f"study-map-mobile.{lang}.svg"))
            for s in meta["studies"]:
                self.assertIn(bv.NAMES[s["slug"]][li], desc)
                if s.get("patent"):
                    self.assertIn(s["patent"], desc)

    def test_study_map_twin_status_labels_stay_inside_their_row(self):
        """The visibility label is anchored at the row's right padding; the shape left of it uses a conservative width.

        Widths are of DejaVu Sans Bold at 14 units, the first font in the theme's stack, measured in a browser; the
        flat 0.64 em estimate undercounted the Cyrillic capitals and the labels ran ~8 units out of their row.
        """
        import build_visuals as bv
        measured = {"PUBLIC": 52.9, "PRIVATE": 60.2, "ПУБЛИЧНОЕ": 93.2, "ПРИВАТНОЕ": 90.5}
        for label, width in measured.items():
            self.assertGreaterEqual(bv.est_label(label, 14), width + 6, label)
        for lang in ("en", "ru"):
            raw = read(os.path.join(VISUALS, f"study-map-mobile.{lang}.svg"))
            labels = {bv.T[lang]["pub"], bv.T[lang]["priv"].split(" · ")[0]}
            found = re.findall(r'<text x="([0-9.]+)"[^>]*text-anchor="(\w+)"[^>]*>(%s)</text>' % "|".join(labels), raw)
            found = [f for f in found if float(f[0]) > bv.MW / 2]           # the legend at the top is left-aligned
            self.assertEqual(len(found), 14, lang)
            for x, anchor, _ in found:
                self.assertEqual(anchor, "end", lang)
                self.assertEqual(float(x), bv.MW - bv.MPAD - 12 - 12, lang)   # panel padding 12, row padding 12

    def test_pages_offer_the_phone_twin_and_sources_exist(self):
        r = subprocess.run([sys.executable, os.path.join(ROOT, "tools/mobile_pictures.py"), "--check"],
                           capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(r.returncode, 0, r.stdout[-3000:])

    def test_twin_names(self):
        self.assertEqual(mobile_pictures.twin("a/b/x.en.svg"), "a/b/x-mobile.en.svg")
        self.assertEqual(mobile_pictures.twin("x.svg"), "x-mobile.svg")

    def test_markup_is_idempotent_and_keeps_alt(self):
        page = os.path.join(ROOT, "README.md")
        line = '![a "b" & c](docs/assets/visuals/streams.en.svg)'
        once = mobile_pictures.to_picture(line, page)
        self.assertIn('srcset="docs/assets/visuals/streams-mobile.en.svg"', once)
        self.assertIn('alt="a &quot;b&quot; &amp; c"', once)
        self.assertEqual(mobile_pictures.to_picture(once, page), once)
        self.assertEqual(mobile_pictures.to_picture("![x](docs/assets/visuals/none.en.svg)", page),
                         "![x](docs/assets/visuals/none.en.svg)")

    def test_figure_descriptions_equal_the_twin_desc(self):
        blocks = 0
        for page in mobile_pictures.pages():
            text = read(page)
            for line in text.split("\n"):
                if not mobile_pictures.FIG_LINE.fullmatch(line):
                    continue
                src, alt = mobile_pictures.figure_of(line)
                desc = mobile_pictures.figure_desc(src, page)
                tail = text.split(line, 1)[1]
                m = re.match(r"\n\n<details><summary>(Figure description|Описание рисунка)</summary>\n\n(.*?)\n\n</details>", tail, re.S)
                if desc and len(desc) > len(alt):
                    self.assertTrue(m, "no description under %s in %s" % (src, page))
                    self.assertEqual(mobile_pictures.unescape_text(m.group(2)), desc, "%s in %s" % (src, page))
                    self.assertEqual(m.group(1), "Описание рисунка" if src.endswith(".ru.svg") else "Figure description")
                    blocks += 1
                else:
                    self.assertFalse(m, "description under %s although the desc is no longer than the alt" % src)
        self.assertEqual(blocks, 6)

    def test_descriptions_are_idempotent_and_replace(self):
        page = os.path.join(ROOT, "README.md")
        line = ('<picture><source media="(max-width: 600px)" srcset="docs/assets/visuals/streams-mobile.en.svg">'
                '<img src="docs/assets/visuals/streams.en.svg" alt="x"></picture>')
        once = mobile_pictures.add_descriptions(line + "\n\nnext", page)
        self.assertIn("<summary>Figure description</summary>", once)
        self.assertEqual(mobile_pictures.add_descriptions(once, page), once)
        stale = once.replace("<summary>Figure description</summary>\n\n", "<summary>Figure description</summary>\n\nOLD ")
        self.assertEqual(mobile_pictures.add_descriptions(stale, page), once)
        # archive copies are never touched
        self.assertEqual(mobile_pictures.add_descriptions(line, os.path.join(ROOT, "archive", "x.md")), line)

    def test_icons_without_source_are_not_touched(self):
        icon = '| <img src="docs/assets/visuals/icons/overview.svg" width="28" alt=""> | **x** |'
        self.assertEqual(mobile_pictures.to_picture(icon, os.path.join(ROOT, "README.md")), icon)

    def test_page_tables_are_narrow(self):
        """A table with more than three columns runs off a 390 px screen; the wide README tables are drawn in one or two."""
        for page in mobile_pictures.pages():
            for line in read(page).split("\n"):
                if re.match(r"^\|[:\-| ]+\|$", line):
                    self.assertLessEqual(line.count("|") - 1, 3, "%s: %s" % (os.path.relpath(page, ROOT), line))

    def test_readmes_keep_the_same_table_shapes(self):
        """README.md and README.ru.md carry the same content: the same tables, with the same number of rows and columns."""
        def shapes(p):
            out, cur = [], None
            for line in read(p).split("\n"):
                if line.startswith("|"):
                    cur = (cur or []) + [line.count(" | ") + 1]
                elif cur:
                    out.append(tuple(cur))
                    cur = None
            return out
        self.assertEqual(shapes(os.path.join(ROOT, "README.md")), shapes(os.path.join(ROOT, "README.ru.md")))


if __name__ == "__main__":
    unittest.main()
