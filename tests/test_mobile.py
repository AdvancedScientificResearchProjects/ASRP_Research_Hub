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
                shown.add(os.path.relpath(os.path.normpath(os.path.join(os.path.dirname(str(page)), src)), ROOT))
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
            dw, dh = map(float, re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', read(svg.replace("-mobile", ""))).groups())
            # portrait, or (a short page header such as a one-study family) at least far taller-for-its-width than
            # the desktop figure it replaces
            self.assertTrue(h > w or h / w >= 2 * dh / dw, name + " is not a portrait variant")
            sizes = [float(x) for x in re.findall(r'font-size="([0-9.]+)"', raw)]
            # 14 units at 440 wide is 12.4 px on a 390 px screen
            self.assertGreaterEqual(min(sizes) * 390 / w, 12, name + " has text below 12 px at 390 px")
            self.assertNotIn("<animate", raw, name + " is animated")

    def test_hub_figures_are_current(self):
        r = subprocess.run([sys.executable, os.path.join(ROOT, "tools/build_hub_figures.py"), "--check"],
                           capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(r.returncode, 0, r.stdout[-3000:] + r.stderr[-2000:])

    def test_study_map_carries_every_study_and_patent(self):
        """The study map (tools/build_hub_figures.py) names every study; its description also gives each patent number."""
        import yaml
        meta = yaml.safe_load(read(os.path.join(ROOT, "metadata.yaml")))
        apps = [(x, q["application"]) for q in meta["patents"] for x in q.get("studies") or []]
        self.assertTrue(apps)
        for lang in ("en", "ru"):
            for name in (f"study-map.{lang}.svg", f"study-map-mobile.{lang}.svg"):
                text = svg_text(read(os.path.join(VISUALS, name)))
                desc = mobile_pictures.svg_desc(os.path.join(VISUALS, name))
                for s in meta["studies"]:
                    self.assertIn(s[f"short_{lang}"].split()[0], text, (name, s["slug"]))
                    self.assertIn(s[f"short_{lang}"], desc, (name, s["slug"]))
                for _, app in apps:
                    self.assertIn(app, desc, (name, app))

    def test_hub_figures_label_patents_and_imprint_honestly(self):
        """A patent is always an application that is not granted; ASRP Science is ASRP's own imprint (visual-design rules)."""
        for lang, granted, imprint in (("en", "not granted", "own imprint"), ("ru", "не выдан", "собственный импринт")):
            for name in ("hub-overview", "publications-timeline", "study-map"):
                for suf in ("", "-mobile"):
                    text = svg_text(read(os.path.join(VISUALS, f"{name}{suf}.{lang}.svg")))
                    self.assertIn(granted, text, f"{name}{suf}.{lang}")
                    self.assertIn(imprint, text, f"{name}{suf}.{lang}")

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
        self.assertGreaterEqual(blocks, 6)                             # README figures + figures on generated pages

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

    # ------------------------------------------------------------------ README tables on a 390 px screen
    # github-markdown-css draws a table as a block of its own (max-width 100 %, overflow auto): a table wider than the
    # screen scrolls inside its own box, the page does not (ASRP_VISUAL_STANDARD.md section 7). Two tables are stacked
    # into "key | everything else" so that they fit with no sideways scroll at all; the others keep their columns and
    # are allowed to scroll in their box on a phone (docs/PHONE_CHECK.md, "Known in advance").
    # The registry tables live on the generated index pages (docs/studies, docs/families) in the stacked form; the
    # landing README shows the publication channels as a figure with a bullet list (no table) and keeps the team table
    # with three columns, allowed to scroll in its box on a phone.
    SCROLLING_TABLES = {
        "README.md": ["| Name | Role | Responsibilities |"],
        "README.ru.md": ["| ФИО | Роль | Обязанности |"],
    }
    # Pages whose stacked tables are checked, with the number of stacked tables each must have.
    STACKED_PAGES = {"README.md": 0, "README.ru.md": 0,
                     "docs/studies/README.md": 1, "docs/studies/README.ru.md": 1,
                     "docs/families/README.md": 1, "docs/families/README.ru.md": 1}
    # At 390 px the article is 358 px wide; minus the "#" column (~48 px) and the cell padding (26 px) the stacked
    # cell holds 284 px. Measured in Chromium with github-markdown-css, the widest unbreakable run of text was 0.50 em
    # per letter (proportional, 16 px) and 0.60 em (code, 13.6 px); the estimate below uses 0.62 em and 0.62 em.
    STACK_BUDGET_PX = 284

    @staticmethod
    def readme_tables(name):
        tables, cur = [], []
        for line in read(os.path.join(ROOT, name)).split("\n") + [""]:
            if line.startswith("|"):
                cur.append(line)
            elif cur:
                tables.append(cur)
                cur = []
        return tables

    @staticmethod
    def runs(cell):
        """(text, is_code) runs of a cell between line-break opportunities a browser honours: spaces, <br>, U+200B
        (written &#8203;), and after a hyphen. GitHub strips <wbr>, so it is not one."""
        cell = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", cell)                  # link -> its text
        out = []
        for part in re.split(r"(<code>.*?</code>|`[^`]*`)", cell):
            code = part.startswith(("<code>", "`"))
            part = re.sub(r"<br>|&#8203;|\u200b", " ", part)
            part = html.unescape(re.sub(r"<[^>]+>|[`*]", "", part))
            for word in part.split():
                out += [(w, code) for w in re.split(r"(?<=-)", word) if w]
        return out

    def test_no_wbr_github_strips_it(self):
        for name in ("README.md", "README.ru.md"):
            self.assertNotIn("<wbr", read(os.path.join(ROOT, name)), name)

    def test_stacked_tables_fit_a_phone_and_wide_tables_are_declared(self):
        for name, expected in self.STACKED_PAGES.items():
            stacked = 0
            for table in self.readme_tables(name):
                head = table[0]
                cols = table[1].count("|") - 1
                if cols == 2 and " · " in head.split("|")[2]:          # "| # | A · B · C |": the stacked form
                    stacked += 1
                    for row in table[2:]:
                        cell = row.split("|", 2)[2]
                        for word, code in self.runs(cell):
                            px = len(word) * (0.62 * 13.6 if code else 0.62 * 16)
                            self.assertLessEqual(px, self.STACK_BUDGET_PX,
                                                 "%s: %r does not wrap at 390 px; add &#8203; break points" % (name, word))
                elif cols >= 3:
                    self.assertIn(head, self.SCROLLING_TABLES.get(name, []),
                                  "%s: new wide table %r: stack it or declare it here and in PHONE_CHECK" % (name, head))
            self.assertEqual(stacked, expected, name)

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
