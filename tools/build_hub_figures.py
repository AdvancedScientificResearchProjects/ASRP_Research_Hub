#!/usr/bin/env python3
"""Data-driven page figures for ASRP_Research_Hub (EN + RU, desktop + phone twin), with --check.

Every number, label and position is computed from metadata.yaml (schema v2) and, when present, the knowledge
views (docs/knowledge/views.json). Nothing is hand-drawn, nothing is random: the same inputs give byte-identical
SVGs. Never reads private/ (the closed module) or the study submodules.

    python3 tools/build_hub_figures.py            # write docs/assets/visuals/<slot>(-mobile).<lang>.svg
    python3 tools/build_hub_figures.py --check    # exit 1 if a figure is stale, missing or orphaned

Figures (slots are the <!-- figure-slot --> names of tools/build_pages.py; each as <slot>.<lang>.svg and the
phone twin <slot>-mobile.<lang>.svg):
  study-map              families as panels, studies as nodes (area = linked outputs + 1)
  hub-overview           Sankey: study families -> kinds of output (phone: the same counts as a matrix)
  publications-timeline  journal / proposal / preprint / self-published / report / patent application, by date
  evidence-strip         findings per knowledge corner by evidence level E0..E4 (ADR-0006) — PUBLIC studies only;
                         not written while no public study has a finding (the page keeps its slot)
  family-<id>            family page header
  study-<slug>           study page header card

Honesty rules built in (ASRP visual standard §1, §3, §5, §8):
  * visibility, status and output kind are always written as words, and paired with a shape;
  * public is cyan, never "verified" green (public is not validated); E4 alone uses green;
  * a patent is always "application · not granted"; ASRP Science is always "ASRP's own imprint";
  * size encodes a count that is printed next to it; bars are proportional to printed numbers;
  * evidence counts of a study that is not public are never drawn (owner decision, 2026-12-19);
  * every text run is measured with DejaVu Sans advance widths (the widest common fallback) and the build aborts
    if it does not fit its box or the canvas, or if a font is below the floor (phone: 12 units on a 380-wide canvas =
    12.3 px on a 390 px screen, the hub's phone rule, tests/test_mobile.py);
  * no JavaScript, no web fonts, no animation; <title>/<desc> carry the full data in words.

Ported from the owner-accepted prototype (research-hub-prepub-2026-12-19/prototypes/visual-design, 2026-12-19).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import sys
from html import escape
from pathlib import Path

import yaml

# DejaVu Sans advance widths (1/1000 em), regular and bold — the widest common fallback font,
# so a label that fits here also fits in Arial/Helvetica/Liberation. Measured once from DejaVuSans*.ttf.
_CH = ' !"#$%&\'()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\\]^_`abcdefghijklmnopqrstuvwxyz{|}~АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯабвгдежзийклмнопрстуфхцчшщъыьэюяёЁ·—–→←↔…×✓○●◆▲■□◇△“”«»№'
_WR = [318, 401, 460, 838, 636, 950, 780, 275, 390, 390, 500, 838, 318, 361, 318, 337, 636, 636, 636, 636, 636, 636, 636, 636, 636, 636, 337, 337, 838, 838, 838, 531, 1000, 684, 686, 698, 770, 632, 575, 775, 752, 295, 295, 656, 557, 863, 748, 787, 603, 787, 695, 635, 611, 732, 684, 989, 685, 611, 685, 390, 337, 390, 838, 500, 500, 613, 635, 550, 635, 615, 352, 635, 634, 278, 278, 579, 278, 974, 634, 612, 635, 635, 411, 521, 392, 634, 592, 818, 592, 592, 525, 636, 337, 636, 838, 684, 686, 686, 610, 781, 632, 1077, 641, 748, 748, 710, 752, 863, 752, 787, 752, 603, 698, 611, 609, 861, 685, 776, 686, 1069, 1094, 833, 882, 686, 698, 1080, 695, 613, 617, 589, 525, 691, 615, 901, 532, 650, 650, 604, 639, 754, 654, 612, 654, 635, 550, 583, 592, 855, 592, 681, 591, 915, 942, 707, 790, 589, 549, 842, 602, 615, 632, 318, 1000, 500, 838, 838, 838, 1000, 838, 838, 873, 873, 769, 769, 945, 945, 769, 769, 518, 518, 612, 612, 1040]
_WB = [348, 456, 521, 838, 696, 1002, 872, 306, 457, 457, 523, 838, 380, 415, 380, 365, 696, 696, 696, 696, 696, 696, 696, 696, 696, 696, 400, 400, 838, 838, 838, 580, 1000, 774, 762, 734, 830, 683, 683, 821, 837, 372, 372, 775, 637, 995, 837, 850, 733, 850, 770, 720, 682, 812, 774, 1103, 771, 724, 725, 457, 365, 457, 838, 500, 500, 675, 716, 593, 716, 678, 435, 716, 712, 343, 343, 665, 343, 1042, 712, 687, 716, 716, 493, 595, 478, 712, 652, 924, 645, 652, 582, 712, 365, 712, 838, 774, 762, 762, 637, 891, 683, 1224, 710, 837, 837, 817, 831, 995, 837, 850, 837, 733, 734, 682, 771, 992, 771, 928, 808, 1235, 1326, 939, 1036, 762, 734, 1174, 770, 675, 698, 633, 522, 808, 678, 995, 581, 701, 701, 679, 732, 817, 691, 687, 691, 716, 593, 580, 652, 992, 645, 741, 687, 1062, 1105, 751, 904, 632, 593, 972, 642, 678, 683, 380, 1000, 500, 838, 838, 838, 1000, 838, 838, 873, 873, 769, 769, 945, 945, 769, 769, 657, 657, 646, 646, 1203]

_W_REG = dict(zip(_CH, _WR))
_W_BOLD = dict(zip(_CH, _WB))
_W_REG['\u00a0'], _W_BOLD['\u00a0'] = _W_REG[' '], _W_BOLD[' ']

DESKTOP_W, PHONE_W = 1000, 380
# GitHub README column: ~846 px at a 1440 desktop (13 units = 11 px). Phone twin 380 wide: 12 units = 12.3 px on a
# 390 px screen, the same density as the hub's other twins (14 units at 440; tests/test_mobile.py).
FLOOR = {DESKTOP_W: 13, PHONE_W: 12}


class LayoutError(SystemExit):
    pass


def text_w(s: str, size: float, bold: bool = False, mono: bool = False) -> float:
    if mono:
        return len(s) * 0.602 * size * 1.02
    tab = _W_BOLD if bold else _W_REG
    return sum(tab.get(ch, 1000) for ch in s) * size / 1000 * 1.03  # 3 % safety margin


def wrap(s: str, size: float, maxw: float, bold: bool = False, mono: bool = False) -> list[str]:
    words, lines, cur = [], [], ""
    for w in s.split(" "):  # a word too long for the line may break only after its own hyphen
        if "-" in w[1:-1] and text_w(w, size, bold, mono) > maxw and not mono:
            parts = w.split("-")
            words += [p + "-" for p in parts[:-1]] + [parts[-1]]
            words.append(None)  # marker: glue the hyphen pieces without a space
        else:
            words.append(w)
    words = _glue(words)
    for w in words:
        cand = (cur + w if cur.endswith("-") else f"{cur} {w}") if cur else w
        if text_w(cand, size, bold, mono) <= maxw:
            cur = cand
            continue
        if cur:
            lines.append(cur)
        cur = w
        if not mono and text_w(cur, size, bold) > maxw:
            raise LayoutError(f"word too long to wrap without breaking it ({maxw:.0f}px): {cur!r}")
        while text_w(cur, size, bold, mono) > maxw:  # very long mono token (repo name): break by char
            k = len(cur)
            while k > 1 and text_w(cur[:k], size, bold, mono) > maxw:
                k -= 1
            lines.append(cur[:k])
            cur = cur[k:]
    if cur:
        lines.append(cur)
    return lines


def _glue(words):
    """Hyphen pieces carry a trailing '-' and are joined without a space when they share a line."""
    return [w for w in words if w is not None]


def plural_ru(n: int, one: str, few: str, many: str) -> str:
    if n % 10 == 1 and n % 100 != 11:
        return one
    if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14:
        return few
    return many


# ---------------------------------------------------------------------------------------- canvas
class Canvas:
    def __init__(self, w: int, theme: dict):
        self.w, self.els, self.floor = w, [], FLOOR[w]
        self.C, self.F = theme["colors"], theme["fonts"]

    def add(self, s: str) -> None:
        self.els.append(s)

    def text(self, x, y, s, size, *, weight=400, fill=None, anchor="start", mono=False,
             maxw=None, spacing=0.0) -> float:
        if size < self.floor:
            raise LayoutError(f"font {size}px below floor {self.floor}px: {s!r}")
        w = text_w(s, size, weight >= 600, mono) + spacing * len(s)
        if maxw is not None and w > maxw + 0.01:
            raise LayoutError(f"TEXT DOES NOT FIT ({w:.0f} > {maxw:.0f}px): {s!r}")
        x0 = x if anchor == "start" else x - w / 2 if anchor == "middle" else x - w
        if x0 < 8 or x0 + w > self.w - 8:
            raise LayoutError(f"text leaves canvas ({x0:.0f}..{x0 + w:.0f} of {self.w}): {s!r}")
        fam = self.F["mono"] if mono else self.F["sans"]
        sp = f' letter-spacing="{spacing}"' if spacing else ""
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{escape(fam)}" font-size="{size}" '
                 f'font-weight="{weight}" fill="{fill or self.C["text"]}" text-anchor="{anchor}"{sp}>'
                 f'{escape(s)}</text>')
        return w

    def para(self, x, y, s, size, maxw, lh, **kw) -> float:
        """Wrapped paragraph; y is the first baseline; returns the baseline after the last line."""
        for ln in wrap(s, size, maxw, kw.get("weight", 400) >= 600, kw.get("mono", False)):
            self.text(x, y, ln, size, maxw=maxw, **kw)
            y += lh
        return y

    def svg(self, h: float, title: str, desc: str) -> str:
        h = int(math.ceil(h))
        C = self.C
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {h}" width="{self.w}" '
                f'height="{h}" role="img" aria-labelledby="t d"><title id="t">{escape(title)}</title>'
                f'<desc id="d">{escape(desc)}</desc><defs><linearGradient id="bgg" x1="0" y1="0" x2="1" '
                f'y2="1"><stop offset="0" stop-color="{C["bg"]}"/><stop offset="1" stop-color="{C["bg2"]}"/>'
                f'</linearGradient><pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" '
                f'patternTransform="rotate(45)"><rect width="6" height="6" fill="{C["panel"]}"/>'
                f'<line x1="0" y1="0" x2="0" y2="6" stroke="{C["border"]}" stroke-width="2"/></pattern></defs>'
                f'<rect width="{self.w}" height="{h}" rx="18" fill="url(#bgg)"/>'
                f'<rect x="0.5" y="0.5" width="{self.w - 1}" height="{h - 1}" rx="18" fill="none" '
                f'stroke="{C["border"]}"/>')
        return head + "".join(self.els) + "</svg>\n"


# ------------------------------------------------------------------------------------ vocabulary
# Display names come from metadata.yaml: studies[].short_*, families[].name_*, publications[].title_*,
# patents[].name / name_ru. Filled by load(); a missing one fails loudly.
NAMES: dict = {}
FAMILY_NAMES: dict = {}
KINDS = ["journal", "proposal", "preprint", "asrp_science", "report", "patent"]
PUB_KIND = {"journal-article": "journal", "proposal": "proposal", "preprint": "preprint", "self-published": "asrp_science",
            "technical-report": "report"}
# A self-published title that names a validation is quoted and marked "(title)": the title is not a finding.
QUOTED_TITLES = {"inspira-x-clinical-validation"}

T = {
    "en": {
        "kicker": "ASRP RESEARCH HUB",
        "pub": "PUBLIC", "priv": "PRIVATE · not yet published",
        "status": {"Available": "Available", "Descriptive results": "Descriptive results", "Planned, no results": "Planned, no results", "Planned": "Planned",
                   "Not yet published": "Not yet published"},
        "kind": {"journal": "Journal article · external DOI",
                 "proposal": "Proposal / whitepaper · journal DOI",
                 "preprint": "Preprint · not peer-reviewed",
                 "asrp_science": "Self-published · ASRP's own imprint",
                 "report": "Technical report · no DOI",
                 "patent": "Patent application · not granted"},
        "kind_short": {"journal": "journal", "proposal": "proposal", "preprint": "preprint", "asrp_science": "own imprint",
                       "report": "report", "patent": "patent application"},
        "studies": lambda n: f"{n} {'study' if n == 1 else 'studies'}",
        "outputs": lambda n: f"{n} linked {'output' if n == 1 else 'outputs'}",
        "fam_only": lambda n: f"{n} linked to the family only",
        "free_n": lambda n: f"{n} linked to no study or family",
        "families": lambda n: f"{n} {'family' if n == 1 else 'families'}",
        "public_n": lambda n: f"{n} public", "private_n": lambda n: f"{n} private",
        "findings": lambda n: f"{n} {'finding' if n == 1 else 'findings'}",
        "map_k": "PROGRAM MAP",
        "map_t": lambda s, f: f"{s} studies in {f} families",
        "map_s": ("Each node is one study repository (channel 1). Node area grows with the number of "
                  "outputs linked to it in metadata.yaml — not with quality or validation. "
                  "Visibility is always written out."),
        "no_out": "no linked outputs yet",
        "tl_k": "PUBLICATIONS TIMELINE",
        "tl_t": lambda n, a, b: f"{n} dated outputs, {a}–{b}",
        "tl_s": ("Position = publication or filing date from metadata.yaml. A patent application is a "
                 "filing, not a granted patent; ASRP Science is ASRP's own imprint, not independent "
                 "review."),
        "tl_undated": "Not placed — no date in metadata.yaml:",
        "tl_yearonly": "A bar across a whole year = only the year is recorded; the mark sits mid-year.",
        "tl_before": lambda y: f"No dated item before {y} in metadata.yaml.",
        "fl_k": "OUTPUTS BY FAMILY",
        "fl_t": "Which study families produced which kinds of output",
        "fl_s": ("Band width = number of outputs linked to a family (an output linked to two families "
                 "counts once in each). Families with no linked output are shown, not hidden."),
        "fl_none": "No study or family",
        "fl_s_m": ("Number = outputs linked to a family, by kind (an output linked to two families counts "
                   "once in each). Families with no linked output are shown, not hidden."),
        "fl_zero": "0 linked outputs",
        "fl_rg": "Channel 2 · ResearchGate — not linked yet: no flows",
        "fl_left": "STUDY FAMILY (channel 1)", "fl_right": "KIND OF OUTPUT",
        "ev_k": "EVIDENCE STRENGTH",
        "ev_t": lambda n, c: f"{n} recorded findings in {c} knowledge corners, by evidence level",
        "ev_s": ("Counts of findings by the level of support recorded for them (ADR-0006). This is a "
                 "map of how strongly things are shown, not a verdict that they are true."),
        "ev_lv": {"E0": "stated only", "E1": "document exists, data not shown",
                  "E2": "shown on our data, reproducible", "E3": "pre-registered before data",
                  "E4": "independent replication or external review"},
        "ev_none": lambda lv: f"No finding at {lv} yet.",
        "ev_note": ("Only counts are drawn — no claim text. A finding produced by AI alone cannot rise "
                    "above E1; E3/E4 need sign-off by the owners."),
        "ev_all": "All corners",
        "fam_k": "STUDY FAMILY",
        "study_k": "STUDY",
        "card_out": "Linked outputs",
        "card_none": "No linked publications or patent applications yet.",
        "card_more": lambda n: f"+ {n} more",
        "card_ev": "Knowledge corner",
        "card_ev_none": "Knowledge corner: not started.",
        "card_ev_private": "Knowledge corner: not public.",
        "patent_app": lambda a: f"Patent application {a} — not granted",
        "repo_priv": "repository not yet published",
        "src": "Source: metadata.yaml",
        "src_kv": "Source: metadata.yaml + docs/knowledge/views.json",
        "fp": "data fingerprint",
    },
    "ru": {
        "kicker": "НАУЧНЫЙ ХАБ ASRP",
        "pub": "ПУБЛИЧНЫЙ", "priv": "ПРИВАТНЫЙ · ещё не опубликован",
        "status": {"Available": "Доступно", "Descriptive results": "Описательные результаты", "Planned, no results": "Запланировано, результатов нет",
                   "Planned": "Запланировано", "Not yet published": "Ещё не опубликовано"},
        "kind": {"journal": "Статья в журнале · внешний DOI",
                 "proposal": "Предложение / концепция · DOI журнала",
                 "preprint": "Препринт · без рецензирования",
                 "asrp_science": "Самоиздано · собственный импринт ASRP",
                 "report": "Технический отчёт · без DOI",
                 "patent": "Патентная заявка · патент не выдан"},
        "kind_short": {"journal": "журнал", "proposal": "предложение", "preprint": "препринт", "asrp_science": "собственный импринт",
                       "report": "отчёт", "patent": "патентная заявка"},
        "studies": lambda n: f"{n} {plural_ru(n, 'исследование', 'исследования', 'исследований')}",
        "outputs": lambda n: f"{n} {plural_ru(n, 'связанный результат', 'связанных результата', 'связанных результатов')}",
        "fam_only": lambda n: f"из них только с семейством: {n}",
        "free_n": lambda n: f"не связаны ни с исследованием, ни с семейством: {n}",
        "families": lambda n: f"{n} {plural_ru(n, 'семейство', 'семейства', 'семейств')}",
        "public_n": lambda n: f"{n} {plural_ru(n, 'публичное', 'публичных', 'публичных')}",
        "private_n": lambda n: f"{n} {plural_ru(n, 'приватное', 'приватных', 'приватных')}",
        "findings": lambda n: f"{n} {plural_ru(n, 'вывод', 'вывода', 'выводов')}",
        "map_k": "КАРТА ПРОГРАММЫ",
        "map_t": lambda s, f: f"{s} {plural_ru(s, 'исследование', 'исследования', 'исследований')} в {f} {plural_ru(f, 'семействе', 'семействах', 'семействах')}",
        "map_s": ("Каждый узел — один репозиторий исследования (канал 1). Площадь узла растёт с числом "
                  "связанных с ним результатов в metadata.yaml — не с качеством и не с подтверждением. "
                  "Видимость всегда написана словом."),
        "no_out": "связанных результатов пока нет",
        "tl_k": "ХРОНОЛОГИЯ ПУБЛИКАЦИЙ",
        "tl_t": lambda n, a, b: f"{n} {plural_ru(n, 'датированный результат', 'датированных результата', 'датированных результатов')}, {a}–{b}",
        "tl_s": ("Положение = дата публикации или подачи из metadata.yaml. Патентная заявка — это подача, "
                 "а не выданный патент; ASRP Science — собственное издательство ASRP, а не независимое "
                 "рецензирование."),
        "tl_undated": "Не размещено — в metadata.yaml нет даты:",
        "tl_yearonly": "Полоса через весь год = записан только год; отметка стоит в середине года.",
        "tl_before": lambda y: f"В metadata.yaml нет датированных записей ранее {y}\u00a0г.",
        "fl_k": "РЕЗУЛЬТАТЫ ПО СЕМЕЙСТВАМ",
        "fl_t": "Какие семейства исследований дали какие результаты",
        "fl_s": ("Ширина ленты = число результатов, связанных с семейством (результат, связанный с двумя "
                 "семействами, учтён в каждом). Семейства без результатов показаны, а не скрыты."),
        "fl_none": "Без исследования и семейства",
        "fl_s_m": ("Число = результаты, связанные с семейством, по видам (результат, связанный с двумя "
                   "семействами, учтён в каждом). Семейства без результатов показаны, а не скрыты."),
        "fl_zero": "0 связанных результатов",
        "fl_rg": "Канал 2 · ResearchGate — пока не подключён: связей нет",
        "fl_left": "СЕМЕЙСТВО (канал 1)", "fl_right": "ВИД РЕЗУЛЬТАТА",
        "ev_k": "СИЛА ДОКАЗАТЕЛЬСТВ",
        "ev_t": lambda n, c: f"{n} {plural_ru(n, 'вывод', 'вывода', 'выводов')} в {c} {plural_ru(c, 'уголке', 'уголках', 'уголках')} знаний по уровню доказательности",
        "ev_s": ("Число выводов по уровню подтверждения, записанному для них (ADR-0006). Это карта того, "
                 "насколько сильно что-то показано, а не вердикт об истинности."),
        "ev_lv": {"E0": "только заявлено", "E1": "есть документ, данные не показаны",
                  "E2": "показано на наших данных, воспроизводимо", "E3": "пререгистрация до данных",
                  "E4": "независимая репликация или внешняя рецензия"},
        "ev_none": lambda lv: f"Выводов уровня {lv} пока нет.",
        "ev_note": ("Нарисованы только числа — без текста утверждений. Вывод, полученный только ИИ, не "
                    "поднимается выше E1; E3/E4 требуют подписи владельцев."),
        "ev_all": "Все уголки",
        "fam_k": "СЕМЕЙСТВО ИССЛЕДОВАНИЙ",
        "study_k": "ИССЛЕДОВАНИЕ",
        "card_out": "Связанные результаты",
        "card_none": "Связанных публикаций и патентных заявок пока нет.",
        "card_more": lambda n: f"+ ещё {n}",
        "card_ev": "Уголок знаний",
        "card_ev_none": "Уголок знаний: не начат.",
        "card_ev_private": "Уголок знаний: не публичный.",
        "patent_app": lambda a: f"Патентная заявка {a} — патент не выдан",
        "repo_priv": "репозиторий ещё не опубликован",
        "src": "Источник: metadata.yaml",
        "src_kv": "Источник: metadata.yaml + docs/knowledge/views.json",
        "fp": "отпечаток данных",
    },
}
LEVELS = ["E0", "E1", "E2", "E3", "E4"]


# ------------------------------------------------------------------------------------------ data
def _ym(date) -> tuple[int | None, int | None]:
    parts = str(date or "").split("-")
    return (int(parts[0]) if parts[0] else None, int(parts[1]) if len(parts) > 1 else None)


def load(root: Path, views: Path | None) -> dict:
    meta = yaml.safe_load((root / "metadata.yaml").read_text(encoding="utf-8"))
    theme = json.loads((root / "tools" / "theme" / "asrp-dark.json").read_text(encoding="utf-8"))
    NAMES.clear()
    FAMILY_NAMES.clear()
    FAMILY_NAMES.update({f["id"]: (f["name_en"], f["name_ru"]) for f in meta["families"]})
    studies = []
    for s in meta["studies"]:
        s = dict(s)
        if s["family"] not in FAMILY_NAMES or not (s.get("short_en") and s.get("short_ru")):
            raise LayoutError(f"build_hub_figures: {s['slug']} needs short_en/short_ru and a known family")
        NAMES[s["slug"]] = (s["short_en"], s["short_ru"])
        if s["visibility"] != "public" and s["status"] == "Available":
            s["status"] = None              # as on the pages: a private repository is "not yet published", no status
        studies.append(s)
    slugs = {s["slug"] for s in studies}
    fam_of = {s["slug"]: s["family"] for s in studies}
    outs, apps = [], {}
    for p in meta["publications"]:
        if p.get("kind") not in PUB_KIND:
            raise LayoutError(f"build_hub_figures: publication {p['id']} has kind {p.get('kind')!r}; "
                              f"one of {sorted(PUB_KIND)} is needed to draw it honestly")
        y, m = _ym(p.get("date"))
        # the registry keeps the exact title; short_title_* (optional) is only what the canvas draws
        title = (p.get("short_title_en", p["title_en"]), p.get("short_title_ru", p["title_ru"]))
        if p["id"] in QUOTED_TITLES:
            title = (f"“{p['title_en']}” (title)", f"«{p['title_ru'].split(' (')[0]}» (название)")
        st = [x for x in p.get("studies") or [] if x in slugs]
        fams = list(dict.fromkeys(fam_of[x] for x in st)) or ([p["family"]] if p.get("family") else [])
        outs.append({"id": p["id"], "kind": PUB_KIND[p["kind"]], "year": y, "month": m, "doi": p.get("doi"),
                     "studies": st, "fams": fams, "title": title})
    for p in meta["patents"]:
        mm = re.search(r"KZ (\d{4})/", p["application"])
        st = [x for x in p.get("studies") or [] if x in slugs]
        for x in st:
            apps.setdefault(x, []).append(p["application"])
        names = (p["name"].split(" (")[0], (p.get("name_ru") or p["name"]).split(" (")[0])
        outs.append({"id": p["application"], "kind": "patent", "year": int(mm.group(1)) if mm else None,
                     "month": None, "doi": None, "studies": st,
                     "fams": list(dict.fromkeys(fam_of[x] for x in st)),
                     "title": tuple(f"{n}\u00a0— {p['application']}" for n in names)})
    for s in studies:
        if s["slug"] in apps:
            s["patent"] = ", ".join(apps[s["slug"]])
    by_study = {s["slug"]: [o for o in outs if s["slug"] in o["studies"]] for s in studies}
    families = [f["id"] for f in meta["families"] if any(s["family"] == f["id"] for s in studies)]
    public = {s["slug"] for s in studies if s["visibility"] == "public"}
    ev = {}
    if views and views.exists():         # evidence of a study that is not public is never drawn (owner decision)
        vj = json.loads(views.read_text(encoding="utf-8"))
        for slug, started, lv, tot, *_ in vj.get("evidence_map", []):
            if started and slug in public and tot:
                ev[slug] = dict(zip(LEVELS, lv), total=tot)
    fp_src = json.dumps({"s": studies, "o": outs, "e": ev}, sort_keys=True, ensure_ascii=False, default=str)
    return {"meta": meta, "theme": theme, "studies": studies, "outs": outs, "by_study": by_study,
            "families": families, "ev": ev, "fp": hashlib.sha256(fp_src.encode()).hexdigest()[:12]}


# -------------------------------------------------------------------------------------- shapes
def kind_color(C, k):
    return {"journal": C["accent"], "proposal": C["accent"], "preprint": C["text"], "asrp_science": C["implemented"],
            "report": C["planned"], "patent": C["accent2"]}[k]


LEVEL_FILL = lambda C: {"E0": C["planned"], "E1": C["accent2"], "E2": C["accent"], "E3": "#2DD4BF",
                        "E4": C["verified"]}  # E3 teal is the only derived token (between E2 and E4)


def glyph(cv: Canvas, kind: str, x: float, y: float, r: float = 6) -> None:
    c = kind_color(cv.C, kind)
    if kind == "journal":
        cv.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{c}"/>')
    elif kind == "proposal":         # ring with a centre dot: a proposal or whitepaper in a journal, not a research article
        cv.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r - 1:.1f}" fill="none" stroke="{c}" stroke-width="2"/>'
               f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * 0.35:.1f}" fill="{c}"/>')
    elif kind == "preprint":         # hollow circle: an article, not peer-reviewed
        cv.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r - 1:.1f}" fill="none" stroke="{c}" stroke-width="2"/>')
    elif kind == "asrp_science":
        cv.add(f'<path d="M{x:.1f} {y - r * 1.2:.1f}L{x + r * 1.2:.1f} {y:.1f}L{x:.1f} {y + r * 1.2:.1f}'
               f'L{x - r * 1.2:.1f} {y:.1f}Z" fill="{c}"/>')
    elif kind == "report":
        cv.add(f'<rect x="{x - r:.1f}" y="{y - r:.1f}" width="{2 * r:.1f}" height="{2 * r:.1f}" '
               f'rx="1.5" fill="{c}"/>')
    else:
        cv.add(f'<path d="M{x:.1f} {y - r * 1.15:.1f}L{x + r * 1.15:.1f} {y + r * 0.9:.1f}'
               f'L{x - r * 1.15:.1f} {y + r * 0.9:.1f}Z" fill="{c}"/>')


def node(cv: Canvas, s: dict, x: float, y: float, r: float) -> None:
    """Study node: public = filled cyan disc with ring; private = hollow dashed ring. Always
    accompanied by the visibility word elsewhere — the shape is a second channel, not the only one."""
    C = cv.C
    if s["visibility"] == "public":
        cv.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{C["accent"]}" fill-opacity=".85" '
               f'stroke="{C["accent"]}" stroke-width="2"/>')
    else:
        cv.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="url(#hatch)" stroke="{C["muted"]}" '
               f'stroke-width="2" stroke-dasharray="4 3"/>')


def node_r(n_out: int, scale: float = 1.0) -> float:
    return 7 * math.sqrt(n_out + 1) * scale  # node AREA is proportional to (outputs + 1)


def vis_label(t, s):
    return t["pub"] if s["visibility"] == "public" else t["priv"]


def vis_status(t, s, sep=" · "):
    """Visibility in words, then the status when there is one (a private repository has none: not yet published)."""
    return vis_label(t, s) + (f'{sep}{t["status"][s["status"]]}' if s["status"] else "")


def repo_line(t, s):
    """A private study's repository name is not shown (the pages do the same)."""
    return s["repo"] if s["visibility"] == "public" else t["repo_priv"]


def header(cv: Canvas, lang: str, kicker: str, title: str, sub: str) -> float:
    t, pad = T[lang], 28 if cv.w == DESKTOP_W else 20
    maxw = cv.w - 2 * pad
    k = f'{t["kicker"]} · {kicker}'
    if text_w(k, 13, True) + 1.2 * len(k) > maxw:
        k = kicker
    cv.text(pad, 40, k, 13, weight=700, fill=cv.C["accent"], spacing=1.2, maxw=maxw)
    tsize = 26 if cv.w == DESKTOP_W else 21
    y = cv.para(pad, 40 + tsize + 10, title, tsize, maxw, tsize + 6, weight=700)
    return cv.para(pad, y + 2, sub, 14 if cv.w == DESKTOP_W else 13, maxw, 20, fill=cv.C["muted"]) + 4


def footer(cv: Canvas, lang: str, y: float, d: dict, kv: bool = False) -> float:
    t, pad = T[lang], 28 if cv.w == DESKTOP_W else 20
    s = f'{t["src_kv"] if kv else t["src"]} · {t["fp"]} {d["fp"]} · tools/build_hub_figures.py'
    cv.add(f'<line x1="{pad}" y1="{y:.1f}" x2="{cv.w - pad}" y2="{y:.1f}" stroke="{cv.C["border"]}"/>')
    return cv.para(pad, y + 22, s, 13 if cv.w == DESKTOP_W else 12, cv.w - 2 * pad, 18, mono=True,
                   fill=cv.C["muted"]) + 4


def kind_legend(cv: Canvas, lang: str, x: float, y: float, maxw: float, kinds=KINDS) -> float:
    """Legend: glyph + words, flowing into as many lines as needed. Returns the next baseline."""
    t, size, cx = T[lang], 13, x
    for k in kinds:
        w = 18 + text_w(t["kind"][k], size) + 22
        if cx + w > x + maxw and cx > x:
            cx, y = x, y + 24
        glyph(cv, k, cx + 6, y - 4.5, 5.5)
        cv.text(cx + 18, y, t["kind"][k], size, fill=cv.C["muted"])
        cx += w
    return y + 26


def vis_legend(cv: Canvas, lang: str, x: float, y: float, maxw: float) -> float:
    t, cx = T[lang], x
    for vis, lab in (("public", t["pub"]), ("private", t["priv"])):
        w = 22 + text_w(lab, 13, True) + 26
        if cx + w > x + maxw and cx > x:
            cx, y = x, y + 26
        node(cv, {"visibility": vis}, cx + 8, y - 4.5, 6)
        cv.text(cx + 22, y, lab, 13, weight=700, fill=cv.C["text"])
        cx += w
    return y + 26


# ------------------------------------------------------------------------- F1 program map
def program_map(d: dict, lang: str, w: int) -> str:
    t, cv = T[lang], Canvas(w, d["theme"])
    C, studies = cv.C, d["studies"]
    n_pub = sum(s["visibility"] == "public" for s in studies)
    n_out = sum(1 for o in d["outs"] if o["fams"])          # linked to a study or (with no study) to a family
    n_free = len(d["outs"]) - n_out
    y = header(cv, lang, t["map_k"], t["map_t"](len(studies), len(d["families"])), t["map_s"])
    pad = 28 if w == DESKTOP_W else 20
    y = vis_legend(cv, lang, pad, y + 14, w - 2 * pad)
    y = kind_legend(cv, lang, pad, y, w - 2 * pad)
    ncol = 2 if w == DESKTOP_W else 1
    gap = 20
    colw = (w - 2 * pad - gap * (ncol - 1)) / ncol
    tops = [y + 4] * ncol
    pubstr = {True: t["pub"], False: t["priv"]}
    for fam in d["families"]:
        mem = [s for s in studies if s["family"] == fam]
        col = min(range(ncol), key=lambda i: (tops[i], i))
        x0, y0 = pad + col * (colw + gap), tops[col]
        rows = []
        for s in mem:
            name_lines = wrap(NAMES[s["slug"]][lang == "ru"], 15, colw - 150, True)
            meta_lines = wrap(vis_status(t, s), 13,
                              colw - 72)
            rows.append((s, name_lines, meta_lines, 18 + 19 * len(name_lines) + 18 * len(meta_lines)))
        fam_name = FAMILY_NAMES[fam][lang == "ru"]
        cnt = f'{t["studies"](len(mem))} · {fam_count(d, fam, t)}'
        head_lines = wrap(cnt, 13, colw - 32)
        fam_lines = wrap(fam_name, 17, colw - 32, True)
        ph = 46 + 22 * (len(fam_lines) - 1) + 18 * len(head_lines) + sum(r[3] for r in rows) + 6
        cv.add(f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{colw:.1f}" height="{ph:.1f}" rx="12" '
               f'fill="{C["panel"]}" stroke="{C["border"]}"/>'
               f'<rect x="{x0:.1f}" y="{y0:.1f}" width="5" height="{ph:.1f}" rx="2.5" fill="{C["accent2"]}" '
               f'fill-opacity=".7"/>')
        yy = y0 + 28 - 22
        for ln in fam_lines:
            yy += 22
            cv.text(x0 + 18, yy, ln, 17, weight=700, maxw=colw - 32)
        for ln in head_lines:
            yy += 18
            cv.text(x0 + 18, yy, ln, 13, fill=C["muted"], maxw=colw - 32)
        yy += 14
        for s, nl, ml, rh in rows:
            outs = d["by_study"][s["slug"]]
            r = node_r(len(outs))
            node(cv, s, x0 + 36, yy + rh / 2, r)
            ty = yy + 22
            for ln in nl:
                cv.text(x0 + 72, ty, ln, 15, weight=700, maxw=colw - 150)
                ty += 19
            for ln in ml:
                cv.text(x0 + 72, ty - 1, ln, 13, fill=C["accent"] if s["visibility"] == "public"
                        else C["muted"], weight=700 if s["visibility"] == "public" else 400, maxw=colw - 72)
                ty += 18
            # output pips, right-aligned in the first name line, + a count word
            if outs:
                px = x0 + colw - 18 - 14 * (len(outs) - 1)
                for i, o in enumerate(sorted(outs, key=lambda o: KINDS.index(o["kind"]))):
                    glyph(cv, o["kind"], px + 14 * i, yy + 17, 5)
                cv.text(x0 + colw - 12, yy + 22 + 17, f"{len(outs)}", 13, anchor="end", fill=C["muted"])
            yy += rh
            cv.add(f'<line x1="{x0 + 66:.1f}" y1="{yy - 2:.1f}" x2="{x0 + colw - 12:.1f}" y2="{yy - 2:.1f}" '
                   f'stroke="{C["border"]}" stroke-opacity=".5"/>')
        tops[col] = y0 + ph + gap
    y = footer(cv, lang, max(tops) + 4, d)
    desc = (f'{t["map_t"](len(studies), len(d["families"]))}; {t["public_n"](n_pub)}, '
            f'{t["private_n"](len(studies) - n_pub)}; {t["outputs"](n_out)}; {t["free_n"](n_free)}. ' +
            "; ".join(f'{FAMILY_NAMES[f][lang == "ru"]} ({fam_count(d, f, t)}): ' + ", ".join(
                f'{NAMES[s["slug"]][lang == "ru"]} ({vis_status(t, s, ", ")}, '
                f'{t["outputs"](len(d["by_study"][s["slug"]]))}'
                + (f', {t["patent_app"](s["patent"])}' if s.get("patent") else "") + ")"
                for s in studies if s["family"] == f)
                for f in d["families"]))
    return cv.svg(y, f'{t["kicker"]} — {t["map_k"]}', desc)


def fam_count(d: dict, fam: str, t: dict) -> str:
    """Outputs linked to a family: through its studies, plus those linked to the family with no study named."""
    only = sum(1 for o in d["outs"] if fam in o["fams"] and not o["studies"])
    return t["outputs"](sum(fam in o["fams"] for o in d["outs"])) + (f', {t["fam_only"](only)}' if only else "")


# ---------------------------------------------------------------------------- F2 timeline
def _label(o, lang):
    return o["title"][lang == "ru"]


def timeline(d: dict, lang: str, w: int) -> str:
    t, cv = T[lang], Canvas(w, d["theme"])
    C = cv.C
    dated = [o for o in d["outs"] if o["year"]]
    undated = [o for o in d["outs"] if not o["year"]]
    y0, y1 = min(o["year"] for o in dated), max(max(o["year"] for o in dated), 2026)
    pad = 28 if w == DESKTOP_W else 20
    y = header(cv, lang, t["tl_k"], t["tl_t"](len(dated), y0, y1), t["tl_s"])
    pos = lambda o: o["year"] + ((o["month"] - 0.5) / 12 if o["month"] else 0.5)
    if w == DESKTOP_W:
        y += 14
        lx, ax0, ax1 = pad, 250, w - pad - 10
        X = lambda v: ax0 + (v - y0) / (y1 + 1 - y0) * (ax1 - ax0)
        top = y + 6
        lanes = []
        for k in KINDS:
            items = sorted((o for o in dated if o["kind"] == k), key=lambda o: (pos(o), o["id"]))
            rows_end, placed = [], []
            for o in items:
                lab, x = _label(o, lang), X(pos(o))
                lw = text_w(lab, 13) + 6
                if x + 12 + lw <= ax1:
                    a, b, anchor, tx = x - 8, x + 12 + lw, "start", x + 12
                else:
                    a, b, anchor, tx = x - 12 - lw, x + 8, "end", x - 12
                ri = next((i for i, e in enumerate(rows_end) if a > e + 8), None)
                if ri is None:
                    rows_end.append(b)
                    ri = len(rows_end) - 1
                else:
                    rows_end[ri] = b
                placed.append((o, x, tx, anchor, ri, lab))
            lanes.append((k, placed, max(1, len(rows_end))))
        # year grid
        total_h = sum(40 + 26 * n for _, _, n in lanes)
        for yr in range(y0, y1 + 2):
            gx = X(yr)
            cv.add(f'<line x1="{gx:.1f}" y1="{top:.1f}" x2="{gx:.1f}" y2="{top + total_h:.1f}" '
                   f'stroke="{C["border"]}" stroke-dasharray="2 4"/>')
            if yr <= y1:
                cv.text(X(yr + 0.5), top + total_h + 22, str(yr), 14, weight=700, anchor="middle",
                        fill=C["muted"])
        yy = top
        for i, (k, placed, n) in enumerate(lanes):
            lh = 40 + 26 * n
            if i % 2 == 0:
                cv.add(f'<rect x="{pad}" y="{yy:.1f}" width="{w - 2 * pad}" height="{lh}" rx="8" '
                       f'fill="{C["panel"]}" fill-opacity=".6"/>')
            ll = wrap(t["kind"][k], 13, ax0 - lx - 30, True)
            glyph(cv, k, lx + 12, yy + 22 - 4.5, 6)
            ty = yy + 22
            for ln in ll:
                cv.text(lx + 26, ty, ln, 13, weight=700, maxw=ax0 - lx - 30)
                ty += 17
            cv.text(lx + 26, ty, f"n = {len(placed)}", 13, fill=C["muted"])
            for o, x, tx, anchor, ri, lab in placed:
                cy = yy + 26 + 26 * ri
                if not o["month"]:  # year-only date: show the whole year it may fall in
                    cv.add(f'<line x1="{X(o["year"]) + 3:.1f}" y1="{cy + 11:.1f}" x2="{X(o["year"] + 1) - 3:.1f}" '
                           f'y2="{cy + 11:.1f}" stroke="{kind_color(C, k)}" stroke-opacity=".6" stroke-width="2" '
                           f'stroke-linecap="round"/>')
                glyph(cv, k, x, cy, 6.5)
                cv.text(tx, cy + 4.5, lab, 13, anchor=anchor)
            yy += lh
        y = top + total_h + 48
        y = cv.para(pad, y, t["tl_yearonly"], 13, w - 2 * pad, 18, fill=C["muted"])
    else:
        y = kind_legend(cv, lang, pad, y + 14, w - 2 * pad)
        spine = pad + 12
        years = sorted({o["year"] for o in dated}, reverse=True)
        ystart = y
        for yr in years:
            cv.text(spine + 18, y + 6, str(yr), 18, weight=700, fill=C["accent"])
            cv.add(f'<circle cx="{spine}" cy="{y}" r="5" fill="{C["bg"]}" stroke="{C["accent"]}" '
                   f'stroke-width="2"/>')
            y += 32
            for o in sorted((o for o in dated if o["year"] == yr),
                            key=lambda o: (-(o["month"] or 0), KINDS.index(o["kind"]), o["id"])):
                glyph(cv, o["kind"], spine, y - 4.5, 6)
                mw = w - pad - spine - 18
                when = f'{o["year"]}-{o["month"]:02d}' if o["month"] else str(o["year"])
                y = cv.para(spine + 18, y, _label(o, lang), 14, mw, 19, weight=700)
                y = cv.para(spine + 18, y - 1, f'{when} · {t["kind"][o["kind"]]}', 13, mw, 18,
                            fill=C["muted"]) + 8
            y += 6
        cv.add(f'<line x1="{spine}" y1="{ystart - 10}" x2="{spine}" y2="{y - 20:.1f}" stroke="{C["border"]}" '
               f'stroke-width="2"/>')
        cv.els.insert(0, cv.els.pop())  # spine behind glyphs
    if undated:
        y = cv.para(pad, y + 6, t["tl_undated"] + " " + "; ".join(_label(o, lang) for o in undated),
                    13, w - 2 * pad, 18, fill=C["muted"])
    y = cv.para(pad, y + 2, t["tl_before"](y0), 13, w - 2 * pad, 18, fill=C["muted"])
    y = footer(cv, lang, y + 6, d)
    desc = (t["tl_t"](len(dated), y0, y1) + ". " + "; ".join(
        f'{o["year"]}{"-%02d" % o["month"] if o["month"] else ""} {t["kind_short"][o["kind"]]}: {_label(o, lang)}'
        for o in sorted(dated, key=lambda o: (pos(o), o["id"]))) +
        (". " + t["tl_undated"] + " " + "; ".join(_label(o, lang) for o in undated) if undated else ""))
    return cv.svg(y, f'{t["kicker"]} — {t["tl_k"]}', desc)


# ------------------------------------------------------------------------- F3 outputs flow
def outputs_flow(d: dict, lang: str, w: int) -> str:
    if w == PHONE_W:
        return outputs_matrix(d, lang, w)
    t, cv = T[lang], Canvas(w, d["theme"])
    C = cv.C
    left = d["families"] + ["__none__"]
    flows = {}
    for o in d["outs"]:
        fams = o["fams"] or ["__none__"]
        for f in fams:
            flows[(f, o["kind"])] = flows.get((f, o["kind"]), 0) + 1
    lval = {f: sum(v for (a, _), v in flows.items() if a == f) for f in left}
    rval = {k: sum(v for (_, b), v in flows.items() if b == k) for k in KINDS}
    pad = 28 if w == DESKTOP_W else 20
    y = header(cv, lang, t["fl_k"], t["fl_t"], t["fl_s"])
    if w == DESKTOP_W:
        llab_r, bar_l, bar_r, rlab_l, U, lsz = 300, 312, 676, 704, 22, 15
    else:
        llab_r, bar_l, bar_r, rlab_l, U, lsz = 156, 164, 284, 300, 16, 14
    bw = 10
    y += 14
    hs = 12 if w == PHONE_W else 13
    hdr_l = wrap(t["fl_left"], hs, llab_r - pad, True)
    hdr_r = wrap(t["fl_right"], hs, w - pad - rlab_l, True)
    for i, ln in enumerate(hdr_l):
        cv.text(llab_r, y + 16 * i, ln, hs, weight=700, anchor="end", fill=C["muted"], maxw=llab_r - pad)
    for i, ln in enumerate(hdr_r):
        cv.text(rlab_l, y + 16 * i, ln, hs, weight=700, fill=C["muted"])
    top = y + 16 * max(0, len(hdr_l) - 1, len(hdr_r) - 1) + 20

    def lab_lines(name, sub, maxw):
        return wrap(name, lsz, maxw, True), wrap(sub, lsz - 2, maxw)

    # left slots
    lslots, yy = {}, top
    for f in left:
        name = t["fl_none"] if f == "__none__" else FAMILY_NAMES[f][lang == "ru"]
        mem = [s for s in d["studies"] if s["family"] == f]
        sub = (t["outputs"](lval[f]) if f == "__none__" else
               f'{t["studies"](len(mem))} · ' + (t["outputs"](lval[f]) if lval[f] else t["fl_zero"]))
        nl, sl = lab_lines(name, sub, llab_r - pad - 4)
        lab_h = (lsz + 4) * len(nl) + (lsz + 2) * len(sl)
        bar_h = lval[f] * U
        slot = max(bar_h, lab_h + 6)
        lslots[f] = (yy, bar_h, slot, nl, sl)
        yy += slot + 12
    lbottom = yy
    # right slots
    rslots, yy = {}, top
    for k in KINDS:
        nl = wrap(t["kind"][k], lsz, w - pad - rlab_l - 18, True)
        lab_h = (lsz + 4) * len(nl) + (lsz + 2)
        bar_h = rval[k] * U
        slot = max(bar_h, lab_h + 6)
        rslots[k] = (yy, bar_h, slot, nl)
        yy += slot + 12
    rbottom = yy
    # bands
    loff = {f: lslots[f][0] for f in left}
    roff = {k: rslots[k][0] for k in KINDS}
    for f in left:
        for k in KINDS:
            v = flows.get((f, k), 0)
            if not v:
                continue
            h = v * U
            a0, b0 = loff[f], roff[k]
            loff[f] += h
            roff[k] += h
            xa, xb = bar_l + bw, bar_r
            mx = (xa + xb) / 2
            cv.add(f'<path d="M{xa} {a0:.1f}C{mx:.1f} {a0:.1f} {mx:.1f} {b0:.1f} {xb} {b0:.1f}'
                   f'L{xb} {b0 + h:.1f}C{mx:.1f} {b0 + h:.1f} {mx:.1f} {a0 + h:.1f} {xa} {a0 + h:.1f}Z" '
                   f'fill="{kind_color(C, k)}" fill-opacity=".38" stroke="{kind_color(C, k)}" '
                   f'stroke-opacity=".7" stroke-width="0.8"/>')
    for f in left:
        y_, bh, slot, nl, sl = lslots[f]
        if bh:
            cv.add(f'<rect x="{bar_l}" y="{y_:.1f}" width="{bw}" height="{bh:.1f}" rx="2" fill="{C["text"]}"/>')
        else:  # zero: an outlined stub, visibly empty
            cv.add(f'<rect x="{bar_l}" y="{y_:.1f}" width="{bw}" height="10" rx="2" fill="none" '
                   f'stroke="{C["muted"]}" stroke-dasharray="2 2"/>')
        ty = y_ + lsz
        for ln in nl:
            cv.text(llab_r, ty, ln, lsz, weight=700, anchor="end", maxw=llab_r - pad - 4)
            ty += lsz + 4
        for ln in sl:
            cv.text(llab_r, ty - 2, ln, lsz - 2, anchor="end", fill=C["muted"], maxw=llab_r - pad - 4)
            ty += lsz + 2
    for k in KINDS:
        y_, bh, slot, nl = rslots[k]
        cv.add(f'<rect x="{bar_r}" y="{y_:.1f}" width="{bw}" height="{max(bh, 2):.1f}" rx="2" '
               f'fill="{kind_color(C, k)}"/>')
        glyph(cv, k, rlab_l + 6, y_ + lsz - 5, 5.5)
        ty = y_ + lsz
        for ln in nl:
            cv.text(rlab_l + 18, ty, ln, lsz, weight=700, maxw=w - pad - rlab_l - 18)
            ty += lsz + 4
        cv.text(rlab_l + 18, ty - 2, f"n = {rval[k]}", lsz - 2, fill=C["muted"])
    y = max(lbottom, rbottom) + 6
    # Channel 2: present as an existing but not yet linked, empty surface
    rg = wrap(t["fl_rg"], 13, w - 2 * pad - 40)
    bh = 20 + 18 * len(rg)
    cv.add(f'<rect x="{pad}" y="{y:.1f}" width="{w - 2 * pad}" height="{bh}" rx="10" fill="none" '
           f'stroke="{C["planned"]}" stroke-dasharray="6 5"/>')
    for i, ln in enumerate(rg):
        cv.text(pad + 20, y + 24 + 18 * i, ln, 13, fill=C["muted"])
    y = footer(cv, lang, y + bh + 16, d)
    desc = (t["fl_t"] + ". " + "; ".join(
        f'{t["fl_none"] if f == "__none__" else FAMILY_NAMES[f][lang == "ru"]} → ' +
        (", ".join(f'{t["kind_short"][k]} {flows[(f, k)]}' for k in KINDS if (f, k) in flows) or "0")
        for f in left) + ". " + t["fl_rg"])
    return cv.svg(y, f'{t["kicker"]} — {t["fl_k"]}', desc)


def flow_counts(d):
    left = d["families"] + ["__none__"]
    flows = {}
    for o in d["outs"]:
        for f in o["fams"] or ["__none__"]:
            flows[(f, o["kind"])] = flows.get((f, o["kind"]), 0) + 1
    return left, flows


def outputs_matrix(d: dict, lang: str, w: int) -> str:
    """Phone twin of the Sankey: the same counts as a family x kind matrix (a Sankey's labels do
    not fit a 358 px column without breaking words)."""
    t, cv = T[lang], Canvas(w, d["theme"])
    C, pad = cv.C, 20
    left, flows = flow_counts(d)
    y = header(cv, lang, t["fl_k"], t["fl_t"], t["fl_s_m"])
    y = kind_legend(cv, lang, pad, y + 14, w - 2 * pad)
    lab_w = 152
    cw = (w - 2 * pad - lab_w) / len(KINDS)
    for i, k in enumerate(KINDS):
        glyph(cv, k, pad + lab_w + cw * (i + 0.5), y + 2, 7)
    y += 20
    cv.add(f'<line x1="{pad}" y1="{y:.1f}" x2="{w - pad}" y2="{y:.1f}" stroke="{C["border"]}"/>')
    for f in left:
        name = t["fl_none"] if f == "__none__" else FAMILY_NAMES[f][lang == "ru"]
        nl = wrap(name, 13, lab_w - 4, True)
        n_st = sum(1 for s in d["studies"] if s["family"] == f)
        sub = [] if f == "__none__" else wrap(t["studies"](n_st), 12, lab_w - 8)
        rh = 14 + 18 * len(nl) + 16 * len(sub)
        ty = y + 22
        for ln in nl:
            cv.text(pad, ty, ln, 13, weight=700, maxw=lab_w - 4)
            ty += 18
        for ln in sub:
            cv.text(pad, ty - 2, ln, 12, fill=C["muted"], maxw=lab_w - 8)
            ty += 16
        for i, k in enumerate(KINDS):
            v = flows.get((f, k), 0)
            cx = pad + lab_w + cw * (i + 0.5)
            if v:
                cv.add(f'<rect x="{cx - 17:.1f}" y="{y + 8:.1f}" width="34" height="26" rx="6" '
                       f'fill="{kind_color(C, k)}" fill-opacity="{min(0.35 + 0.2 * v, 1):.2f}"/>')
                cv.text(cx, y + 26, str(v), 14, weight=700, anchor="middle", fill=C["bg"])
            else:
                cv.text(cx, y + 26, "0", 13, anchor="middle", fill=C["muted"])
        y += rh
        cv.add(f'<line x1="{pad}" y1="{y:.1f}" x2="{w - pad}" y2="{y:.1f}" stroke="{C["border"]}" '
               f'stroke-opacity=".6"/>')
    rg = wrap(t["fl_rg"], 13, w - 2 * pad - 40)
    bh = 20 + 18 * len(rg)
    y += 14
    cv.add(f'<rect x="{pad}" y="{y:.1f}" width="{w - 2 * pad}" height="{bh}" rx="10" fill="none" '
           f'stroke="{C["planned"]}" stroke-dasharray="6 5"/>')
    for i, ln in enumerate(rg):
        cv.text(pad + 20, y + 24 + 18 * i, ln, 13, fill=C["muted"])
    y = footer(cv, lang, y + bh + 16, d)
    desc = (t["fl_t"] + ". " + "; ".join(
        f'{t["fl_none"] if f == "__none__" else FAMILY_NAMES[f][lang == "ru"]} → ' +
        (", ".join(f'{t["kind_short"][k]} {flows[(f, k)]}' for k in KINDS if (f, k) in flows) or "0")
        for f in left) + ". " + t["fl_rg"])
    return cv.svg(y, f'{t["kicker"]} — {t["fl_k"]}', desc)


# ------------------------------------------------------------------------ F4 evidence strip
def ev_bar(cv: Canvas, x, y, w, h, ev: dict, labels=True) -> None:
    C, F, tot = cv.C, LEVEL_FILL(cv.C), ev["total"]
    cv.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" rx="3" fill="{C["panel_hi"]}"/>')
    cx = x
    for lv in LEVELS:
        if not ev[lv]:
            continue
        sw = w * ev[lv] / tot
        cv.add(f'<rect x="{cx:.1f}" y="{y:.1f}" width="{sw:.2f}" height="{h}" fill="{F[lv]}"/>')
        lab = f"{lv} {ev[lv]}"
        if labels and text_w(lab, 13, True) + 10 <= sw and h >= 18:
            cv.text(cx + sw / 2, y + h / 2 + 4.5, lab, 13, weight=700, anchor="middle", fill=C["bg"])
        cx += sw
    cv.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" rx="3" fill="none" '
           f'stroke="{C["border"]}"/>')


def ev_counts(ev):
    return " · ".join(f"{lv} {ev[lv]}" for lv in LEVELS)


def level_legend(cv: Canvas, lang, x, y, maxw) -> float:
    t, F = T[lang], LEVEL_FILL(cv.C)
    for lv in LEVELS:
        cv.add(f'<rect x="{x}" y="{y - 11}" width="26" height="14" rx="3" fill="{F[lv]}"/>')
        cv.text(x + 13, y, lv, 12 if cv.w == PHONE_W else 13, weight=700,
                anchor="middle", fill=cv.C["bg"])
        y = cv.para(x + 36, y, t["ev_lv"][lv], 13, maxw - 36, 18, fill=cv.C["muted"]) + 4
    return y


def evidence_strip(d: dict, lang: str, w: int) -> str | None:
    if not d["ev"]:
        return None
    t, cv = T[lang], Canvas(w, d["theme"])
    C = cv.C
    order = [s["slug"] for f in d["families"] for s in d["studies"] if s["family"] == f]
    rows = [c for c in order if c in d["ev"]] + sorted(c for c in d["ev"] if c not in order)
    allev = {lv: sum(d["ev"][c][lv] for c in rows) for lv in LEVELS}
    allev["total"] = sum(d["ev"][c]["total"] for c in rows)
    pad = 28 if w == DESKTOP_W else 20
    y = header(cv, lang, t["ev_k"], t["ev_t"](allev["total"], len(rows)), t["ev_s"])
    y += 12
    if w == DESKTOP_W:
        lw = (w - 2 * pad) / 2 - 10
        y_a = level_legend(cv, lang, pad, y, lw)
        nl = cv.para(pad + lw + 20, y, t["ev_note"], 13, lw, 18, fill=C["muted"])
        miss = [lv for lv in LEVELS if not allev[lv]]
        if miss:
            nl = cv.para(pad + lw + 20, nl + 4, " ".join(t["ev_none"](lv) for lv in miss), 13, lw, 18,
                         weight=700, fill=C["implemented"])
        y = max(y_a, nl) + 10
        lab_r, bx, bw_, rx = 250, 262, 500, w - pad
        for i, c in enumerate(["__all__"] + rows):
            ev = allev if c == "__all__" else d["ev"][c]
            name = t["ev_all"] if c == "__all__" else NAMES.get(c, (c, c))[lang == "ru"]
            nl = wrap(name, 14, lab_r - pad, True)
            rh = max(34, 18 * len(nl) + 12)
            if c == "__all__":
                cv.add(f'<rect x="{pad - 8}" y="{y - 6:.1f}" width="{w - 2 * pad + 16}" height="{rh + 4}" rx="8" '
                       f'fill="{C["panel_hi"]}"/>')
            by = y + rh / 2 - 15
            for k, ln in enumerate(nl):
                cv.text(lab_r, by + 19 - 9 * (len(nl) - 1) + 18 * k, ln, 14, weight=700, anchor="end",
                        maxw=lab_r - pad)
            ev_bar(cv, bx, by + 2, bw_, 24, ev)
            cv.text(rx, by + 19, f'{t["findings"](ev["total"])} · E2+ {ev["E2"] + ev["E3"] + ev["E4"]}', 13,
                    anchor="end", fill=C["muted"], maxw=rx - bx - bw_ - 12)
            y += rh + (14 if c == "__all__" else 4)
    else:
        y = level_legend(cv, lang, pad, y, w - 2 * pad)
        y = cv.para(pad, y + 4, t["ev_note"], 13, w - 2 * pad, 18, fill=C["muted"])
        miss = [lv for lv in LEVELS if not allev[lv]]
        if miss:
            y = cv.para(pad, y + 2, " ".join(t["ev_none"](lv) for lv in miss), 13, w - 2 * pad, 18,
                        weight=700, fill=C["implemented"])
        y += 12
        for c in ["__all__"] + rows:
            ev = allev if c == "__all__" else d["ev"][c]
            name = t["ev_all"] if c == "__all__" else NAMES.get(c, (c, c))[lang == "ru"]
            cv.text(w - pad, y + 14, t["findings"](ev["total"]), 12, anchor="end", fill=C["muted"])
            y = cv.para(pad, y + 14, name, 14, w - 2 * pad - 120, 18, weight=700) - 18
            ev_bar(cv, pad, y + 8, w - 2 * pad, 20, ev, labels=True)
            y = cv.para(pad, y + 46, ev_counts(ev), 12, w - 2 * pad, 16, fill=C["muted"]) + 8
    y = footer(cv, lang, y + 6, d, kv=True)
    desc = (t["ev_t"](allev["total"], len(rows)) + ". " + f'{t["ev_all"]}: {ev_counts(allev)}. ' +
            "; ".join(f'{NAMES.get(c, (c, c))[lang == "ru"]}: {ev_counts(d["ev"][c])} '
                      f'({t["findings"](d["ev"][c]["total"])})' for c in rows) + ". " + t["ev_s"])
    return cv.svg(y, f'{t["kicker"]} — {t["ev_k"]}', desc)


# ----------------------------------------------------------------------- F5 study card
def study_card(d: dict, s: dict, lang: str, w: int) -> str:
    t, cv = T[lang], Canvas(w, d["theme"])
    C = cv.C
    pad = 28 if w == DESKTOP_W else 20
    outs = sorted(d["by_study"][s["slug"]], key=lambda o: (KINDS.index(o["kind"]), -(o["year"] or 0)))
    fam = FAMILY_NAMES[s["family"]][lang == "ru"]
    name = NAMES[s["slug"]][lang == "ru"]
    desktop = w == DESKTOP_W
    lw = 560 if desktop else w - 2 * pad
    kick = f'{t["study_k"]} · {fam}'.upper()
    if text_w(kick, 13, True) + 1.2 * len(kick) <= lw:
        cv.text(pad, 40, kick, 13, weight=700, fill=C["accent"], spacing=1.2, maxw=lw)
    else:  # long family name: wrap instead of tracking
        cv.para(pad, 40 - 17 * (len(wrap(kick, 13, lw, True)) - 1), kick, 13, lw, 17, weight=700,
                fill=C["accent"])
    r = node_r(len(outs), 1.4 if desktop else 1.2)
    nx = pad + 30
    tx = pad + 72
    y = cv.para(tx, 84, name, 26 if desktop else 21, lw - 72, 30, weight=700)
    node(cv, s, nx, 76, min(r, 26))
    if s["visibility"] == "public":     # a private study: the chip below says so; no repository name is shown
        y = cv.para(tx, y - 4, s["repo"], 13, lw - 72, 18, mono=True, fill=C["muted"])
    y += 8
    chips = [(vis_label(t, s), C["accent"] if s["visibility"] == "public" else C["muted"])]
    if s["status"]:
        chips.append((t["status"][s["status"]], C["text"]))
    if s.get("patent"):
        chips.append((t["patent_app"](s["patent"]), C["accent2"]))
    cx, wrapped = pad, False
    for lab, col in chips:
        cw = text_w(lab, 13, True) + 24
        if cx + cw > pad + lw and cx > pad:
            cx, y = pad, y + 34
        lines = [lab]
        if cw > lw:  # too long for one pill: a wrapped tag box instead
            lines = wrap(lab, 13, lw - 24, True)
            cw = max(text_w(ln, 13, True) for ln in lines) + 24
        hh = 28 + 18 * (len(lines) - 1)
        cv.add(f'<rect x="{cx:.1f}" y="{y - 18:.1f}" width="{cw:.1f}" height="{hh}" rx="14" fill="{C["panel"]}" '
               f'stroke="{col}" stroke-opacity=".8"/>')
        for k, ln in enumerate(lines):
            cv.text(cx + 12, y + 1 + 18 * k, ln, 13, weight=700, fill=col, maxw=lw - 24)
        if len(lines) > 1:
            cx, y = pad, y + hh + 6           # the next chip, if any, starts a new row below the box
            wrapped = True
        else:
            cx += cw + 10
            wrapped = False
    y += 12 if wrapped else 30
    # right column (desktop) or continuation (phone): outputs — drawn only when there are some
    if outs:
        if desktop:
            ox, oy, ow = 620, 40, w - pad - 620
            cv.add(f'<line x1="598" y1="28" x2="598" y2="{max(y, 200) - 8:.1f}" stroke="{C["border"]}"/>')
        else:
            ox, oy, ow = pad, y + 6, w - 2 * pad
        cv.text(ox, oy, f'{t["card_out"]} ({len(outs)})', 13, weight=700, fill=C["accent"], maxw=ow)
        oy += 26
        shown = outs[:5]
        for o in shown:
            glyph(cv, o["kind"], ox + 7, oy - 5, 6)
            oy = cv.para(ox + 22, oy, _label(o, lang), 14, ow - 22, 19, weight=700)
            when = f'{o["year"]}-{o["month"]:02d}' if o["year"] and o["month"] else str(o["year"] or "—")
            oy = cv.para(ox + 22, oy - 1, f'{when} · {t["kind_short"][o["kind"]]}', 13, ow - 22, 18,
                         fill=C["muted"]) + 6
        if len(outs) > len(shown):
            oy = cv.para(ox + 22, oy, t["card_more"](len(outs) - len(shown)), 13, ow - 22, 18, fill=C["muted"])
        y = max(y, oy) + 4 if desktop else oy + 4
    ev = d["ev"].get(s["slug"])
    if d["ev"]:
        cv.add(f'<line x1="{pad}" y1="{y:.1f}" x2="{w - pad}" y2="{y:.1f}" stroke="{C["border"]}" '
               f'stroke-opacity=".6"/>')
        y += 26
        if ev:
            cv.text(pad, y, f'{t["card_ev"]}: {t["findings"](ev["total"])}', 13, weight=700,
                    fill=C["accent"], maxw=w - 2 * pad)
            ev_bar(cv, pad, y + 10, w - 2 * pad, 22, ev)
            y = cv.para(pad, y + 52, ev_counts(ev) + " — " + T[lang]["ev_s"].split(". ")[1].rstrip("."),
                        13, w - 2 * pad, 18, fill=C["muted"])
        else:
            y = cv.para(pad, y, t["card_ev_none" if s["visibility"] == "public" else "card_ev_private"], 13, w - 2 * pad, 18, fill=C["muted"])
    y = footer(cv, lang, y + 6, d, kv=bool(d["ev"]))
    desc = (f'{name} — {fam}. {vis_status(t, s, "; ")}; {repo_line(t, s)}. ' +
            (t["patent_app"](s["patent"]) + ". " if s.get("patent") else "") +
            f'{t["card_out"]}: ' + ("; ".join(f'{_label(o, lang)} ({t["kind_short"][o["kind"]]}, '
                                             f'{o["year"] or "—"})' for o in outs) or t["card_none"]) +
            (("." if outs else "") + f' {t["card_ev"]}: {ev_counts(ev)}.' if ev else ""))
    return cv.svg(y, f'{name} — {t["study_k"].lower()}', desc)


# ----------------------------------------------------------------------- F6 family header
def family_header(d: dict, fam: str, lang: str, w: int) -> str:
    t, cv = T[lang], Canvas(w, d["theme"])
    C = cv.C
    pad = 28 if w == DESKTOP_W else 20
    mem = [s for s in d["studies"] if s["family"] == fam]
    outs = {o["id"]: o for o in d["outs"] if fam in o["fams"]}
    n_pub = sum(s["visibility"] == "public" for s in mem)
    n_pat = sum(1 for o in outs.values() if o["kind"] == "patent")
    fname = FAMILY_NAMES[fam][lang == "ru"]
    sub = (f'{t["studies"](len(mem))} · {t["public_n"](n_pub)} · {t["private_n"](len(mem) - n_pub)} · '
           f'{t["outputs"](len(outs))}')
    y = header(cv, lang, t["fam_k"], fname, sub) - 6
    per_row = min(len(mem), 6 if w == DESKTOP_W else 2)
    longest = max(text_w(p, 14, True) for s in mem for p in re.split(r"[ -]", NAMES[s["slug"]][lang == "ru"]))
    while per_row > 1 and (w - 2 * pad) / per_row - 16 < longest:  # never break inside a word
        per_row -= 1
    slot = (w - 2 * pad) / per_row
    y += 14
    for i0 in range(0, len(mem), per_row):
        row = mem[i0:i0 + per_row]
        rh = 0
        rmax = max(node_r(len(d["by_study"][s["slug"]])) for s in row)
        if len(row) > 1:  # family spine: the studies share one line of work
            cv.add(f'<line x1="{pad + slot * 0.5:.1f}" y1="{y + 30:.1f}" x2="{pad + slot * (len(row) - 0.5):.1f}" '
                   f'y2="{y + 30:.1f}" stroke="{C["accent2"]}" stroke-opacity=".5" stroke-width="2"/>')
        for j, s in enumerate(row):
            cx = pad + slot * (j + 0.5)
            n = len(d["by_study"][s["slug"]])
            node(cv, s, cx, y + 30, node_r(n))
            ty = y + 30 + rmax + 22
            for ln in wrap(NAMES[s["slug"]][lang == "ru"], 14, slot - 16, True):
                cv.text(cx, ty, ln, 14, weight=700, anchor="middle", maxw=slot - 16)
                ty += 18
            for ln in wrap(vis_label(t, s), 12 if w == PHONE_W else 13, slot - 16):
                cv.text(cx, ty, ln, 12 if w == PHONE_W else 13, anchor="middle",
                        fill=C["accent"] if s["visibility"] == "public" else C["muted"])
                ty += 17
            fs = 12 if w == PHONE_W else 13
            for ln in wrap(t["outputs"](n) if n else t["no_out"], fs, slot - 8):
                cv.text(cx, ty, ln, fs, anchor="middle", fill=C["muted"], maxw=slot - 8)
                ty += 17
            rh = max(rh, ty - y)
        y += rh + 10
    fev = [d["ev"][s["slug"]] for s in mem if s["slug"] in d["ev"]]
    if fev:
        agg = {lv: sum(e[lv] for e in fev) for lv in LEVELS}
        agg["total"] = sum(e["total"] for e in fev)
        cv.text(pad, y + 8, f'{t["card_ev"]} · {t["findings"](agg["total"])}', 13, weight=700,
                fill=C["accent"], maxw=w - 2 * pad)
        ev_bar(cv, pad, y + 18, w - 2 * pad, 22, agg)
        y = cv.para(pad, y + 60, ev_counts(agg), 13, w - 2 * pad, 18, fill=C["muted"])
    y = footer(cv, lang, y + 6, d, kv=bool(fev))
    desc = (f'{fname}: {sub}. ' + "; ".join(
        f'{NAMES[s["slug"]][lang == "ru"]} ({vis_status(t, s, ", ")})' for s in mem))
    return cv.svg(y, f'{fname} — {t["fam_k"].lower()}', desc)


# ------------------------------------------------------------------------------------ driver
def build(d: dict) -> dict[str, str]:
    out = {}
    for lang in ("en", "ru"):
        for w, suf in ((DESKTOP_W, ""), (PHONE_W, "-mobile")):
            out[f"study-map{suf}.{lang}.svg"] = program_map(d, lang, w)
            out[f"publications-timeline{suf}.{lang}.svg"] = timeline(d, lang, w)
            out[f"hub-overview{suf}.{lang}.svg"] = outputs_flow(d, lang, w)
            ev = evidence_strip(d, lang, w)
            if ev:
                out[f"evidence-strip{suf}.{lang}.svg"] = ev
            for f in d["families"]:
                out[f"family-{f}{suf}.{lang}.svg"] = family_header(d, f, lang, w)
            for s in d["studies"]:
                out[f"study-{s['slug']}{suf}.{lang}.svg"] = study_card(d, s, lang, w)
    return out


OWN = re.compile(r"(study-map|hub-overview|publications-timeline|evidence-strip|family-[\w-]+|study-[\w-]+?)"
                 r"(-mobile)?\.(en|ru)\.svg$")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    ap.add_argument("--out", type=Path, default=None, help="default: <root>/docs/assets/visuals")
    ap.add_argument("--views", type=Path, default=None, help="default: <root>/docs/knowledge/views.json")
    ap.add_argument("--check", action="store_true", help="exit 1 if a figure is stale, missing or orphaned")
    a = ap.parse_args()
    out_dir = a.out or a.root / "docs" / "assets" / "visuals"
    d = load(a.root, a.views or a.root / "docs" / "knowledge" / "views.json")
    files = build(d)
    # orphans: figures of this generator's slots (a renamed study, a removed family) no longer produced
    extra = sorted(p.name for p in out_dir.glob("*.svg") if OWN.fullmatch(p.name) and p.name not in files) \
        if out_dir.exists() else []
    if a.check:
        stale = [p for p, s in files.items() if not (out_dir / p).exists()
                 or (out_dir / p).read_text(encoding="utf-8") != s]
        for p in stale:
            print(f"stale: {p}")
        for p in extra:
            print(f"orphan: {p}")
        if stale or extra:
            print("run: python3 tools/build_hub_figures.py, then python3 tools/build_pages.py")
            return 1
        print(f"hub figures up to date ({len(files)} files)")
        return 0
    for p, s in files.items():
        f = out_dir / p
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(s, encoding="utf-8")
    for p in extra:
        (out_dir / p).unlink()
        print("removed orphan", p)
    print(f"wrote {len(files)} figures to {out_dir.relative_to(a.root) if out_dir.is_relative_to(a.root) else out_dir} "
          f"(data fingerprint {d['fp']})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
