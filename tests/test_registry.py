"""metadata.yaml schema v2: every cross-reference points at an entity that exists, and every entity has its names.

Run:  python3 -m unittest discover -s tests -v
"""
import os
import unittest

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
META = yaml.safe_load(open(os.path.join(ROOT, "metadata.yaml"), encoding="utf-8"))
KINDS = {"journal-article", "proposal", "self-published", "technical-report", "preprint", None}


class RegistryTest(unittest.TestCase):
    def test_programme_areas_are_bilingual_and_reference_registry_entries(self):
        programme = META["hub"]["research_programme"]
        areas = programme["areas"]
        self.assertEqual(len(areas), 6)
        self.assertEqual(len({a["id"] for a in areas}), len(areas))
        targets = {"studies/" + s["slug"] for s in META["studies"] if s["visibility"] == "public"}
        targets.update("publications/" + p["id"] for p in META["publications"])
        for lang in ("en", "ru"):
            for key in ("title", "overview", "mission"):
                self.assertTrue(programme[f"{key}_{lang}"].strip())
            for area in areas:
                self.assertIn(area["reference"], targets)
                for key in ("title", "scope", "label", "example"):
                    self.assertTrue(area[f"{key}_{lang}"].strip(), area["id"])

    def test_ids_are_unique(self):
        for key, field in (("families", "id"), ("studies", "slug"), ("publications", "id"), ("patents", "id")):
            ids = [x[field] for x in META[key]]
            self.assertEqual(len(ids), len(set(ids)), key)

    def test_studies_have_titles_and_a_known_family(self):
        fams = {f["id"] for f in META["families"]}
        for s in META["studies"]:
            self.assertIn(s["family"], fams, s["slug"])
            for k in ("title_en", "title_ru", "short_en", "short_ru"):
                self.assertTrue(s.get(k), f"{s['slug']}: {k}")
            self.assertIn(s["visibility"], ("public", "private"), s["slug"])
        for f in META["families"]:
            self.assertTrue(f.get("name_en") and f.get("name_ru"), f["id"])
            self.assertTrue(any(s["family"] == f["id"] for s in META["studies"]), f"empty family {f['id']}")

    def test_publications_link_to_known_studies_and_folders(self):
        slugs = {s["slug"] for s in META["studies"]}
        fams = {f["id"] for f in META["families"]}
        for p in META["publications"]:
            self.assertIn(p.get("kind"), KINDS, p["id"])
            self.assertTrue(p.get("title_en") and p.get("title_ru"), p["id"])
            for s in p.get("studies") or []:
                self.assertIn(s, slugs, p["id"])
            if p.get("family"):
                self.assertIn(p["family"], fams, p["id"])
            if p.get("report"):
                self.assertTrue(os.path.isdir(os.path.join(ROOT, p["report"])), p["report"])
                if p.get("file"):
                    self.assertTrue(os.path.isfile(os.path.join(ROOT, p["report"], p["file"])), p["file"])
            if (p.get("caveat_en") is None) != (p.get("caveat_ru") is None):
                self.fail(f"{p['id']}: caveat in one language only")

    def test_patents_link_to_known_studies(self):
        slugs = {s["slug"] for s in META["studies"]}
        for p in META["patents"]:
            self.assertTrue(p.get("studies") or (p.get("line_en") and p.get("line_ru")), p["id"])
            for s in p.get("studies") or []:
                self.assertIn(s, slugs, p["id"])


if __name__ == "__main__":
    unittest.main()
