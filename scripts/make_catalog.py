"""Regenerate template/slides.json and guide/slide-catalog.md from the template.
Run after changing the template:  python3 scripts/make_catalog.py
Maintainers only; Claude reads the generated catalog."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_deck import run_groups, box_styles
from pptx.oxml.ns import qn
from pptx import Presentation
from pptx.util import Emu
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, "template", "Hiller-PowerPoint-Template-2027.pptx")
KEYS = {1:"cover",8:"agenda",9:"leader-message",10:"vision-values",11:"services",12:"section",
 13:"title-text",14:"title-text-small",15:"two-columns",16:"comparison",17:"three-columns",18:"text-photo",
 19:"icon-features",20:"process-photo",21:"table",22:"chart-line",23:"chart-bar-takeaways",24:"chart-donut",
 25:"kpi-scorecard",26:"big-numbers",27:"stats-photo",28:"timeline",29:"roadmap",30:"swot",31:"plans-pricing",
 32:"do-dont",33:"team-4",34:"team-6",35:"two-photos",36:"before-after",37:"photo-grid",38:"big-photo",39:"quote",
 40:"quote-photo",41:"testimonials",42:"statement",43:"title-only",44:"blank",45:"contact",46:"closing",
 48:"section-band",49:"cover-mosaic",50:"cover-two-techs",51:"cover-tablet",52:"cover-van",53:"cover-building"}
EXTRA = {"team-6":"Team, two rows of three people.", "chart-bar-takeaways":"Bar chart with a takeaways card.",
         "chart-line":"Line chart, one or more series.", "cover-two-techs":"Alternate cover: two technicians at the van.",
         "cover-tablet":"Alternate cover: technician with a tablet and homeowner.","cover-van":"Alternate cover: technician at the van.",
         "cover-building":"Alternate cover: Hiller van outside a building."}
px = lambda e: round(Emu(e) / 9525)
prs = Presentation(TEMPLATE)
out, md = [], []
md.append("# Slide catalog: Hiller PowerPoint Template 2027\n")
md.append("Generated from `template/Hiller-PowerPoint-Template-2027.pptx` by `scripts/make_catalog.py`. "
          "Positions are in pixels on a 1280 x 720 slide. `max` is a rough character limit that keeps the text inside its box. "
          "Locked parts (logo, overlays, backgrounds) are not listed: they stay as they are.\n")
for idx, s in enumerate(prs.slides, 1):
    if idx not in KEYS: continue
    key = KEYS[idx]
    note = s.notes_slide.notes_text_frame.text.strip() if s.has_notes_slide else ""
    m = re.match(r"Layout: ([^.]+)\.\s*(.*)", note, re.S)
    name, tip = (m.group(1), m.group(2).strip()) if m else (EXTRA.get(key, key), "")
    if key in EXTRA and not m: name = EXTRA[key]
    parts = []
    for sh in s.shapes:
        if "(locked)" in sh.name: continue
        kind = ("chart" if sh.has_chart else "table" if sh.has_table else "picture" if sh.shape_type == 13
                else "text" if sh.has_text_frame and sh.text_frame.text.strip() else "shape")
        if kind == "shape": continue
        d = {"name": sh.name, "kind": kind, "x": px(sh.left), "y": px(sh.top), "w": px(sh.width), "h": px(sh.height)}
        if kind == "text":
            paras = []
            for p in sh.text_frame._txBody.findall(qn("a:p")):
                segs = ["".join(t.text or "" for r in g for t in r.iter(qn("a:t"))) for g in run_groups(p)]
                segs = [x for x in segs if x.strip()]
                if segs: paras.append(segs if len(segs) > 1 else segs[0])
            d["example"] = paras if len(paras) > 1 else (paras[0] if paras else "")
            flat = [x if isinstance(x, str) else " ".join(x) for x in paras]
            longest = max(len(p) for p in flat) if flat else 0
            d["max"] = max(12, int(longest * 1.25) + 4)
            if len(paras) > 1: d["lines"] = len(paras)
            models, styles, is_list, follow = box_styles(sh.text_frame._txBody)
            if is_list and len(paras) > 1:
                d["list"] = True
                seg = lambda p: [x for x in ["".join(t.text or "" for r in g for t in r.iter(qn("a:t"))) for g in run_groups(p)] if x.strip()]
                d["follow"] = follow + 1
                d["styles"] = [(lambda v: v if len(v) > 1 else v[0])(seg(p)) for p in styles]
        elif kind == "picture":
            d["alt"] = sh._element.xpath("./p:nvPicPr/p:cNvPr")[0].get("descr", "")
        elif kind == "chart":
            ch = sh.chart
            d["chart_type"] = str(ch.chart_type).split(" ")[0]
            d["categories"] = list(ch.plots[0].categories)
            d["series"] = {se.name: list(se.values) for se in ch.plots[0].series}
        elif kind == "table":
            t = sh.table
            d["rows"] = [[c.text for c in r.cells] for r in t.rows]
        parts.append(d)
    out.append({"key": key, "template_slide": idx, "name": name, "tip": tip, "parts": parts})
    md.append(f"\n## `{key}`: {name}\n")
    if tip: md.append(f"{tip}\n")
    for d in parts:
        pos = f"at {d['x']},{d['y']} size {d['w']}x{d['h']}"
        if d["kind"] == "text":
            ex = d["example"]
            show = lambda e: " + ".join(f'"{x}"' for x in e) if isinstance(e, list) else f'"{e}"'
            if d.get("list"):
                st = "; ".join(f"style {k+1} {show(e)}" for k, e in enumerate(d["styles"]))
                md.append(f"- `{d['name']}` list, any number of items, max {d['max']} each, {pos}. Item 1 takes style 1, later items style {d['follow']}; pick another with {{\"style\": n, \"text\": ...}}: {st}")
            elif d.get("lines"):
                md.append(f"- `{d['name']}` text, {d['lines']} fixed lines in this order, max {d['max']} each, {pos}: " + " / ".join(show(e) for e in ex))
            else:
                md.append(f"- `{d['name']}` text, max {d['max']}, {pos}: {show(ex)}")
        elif d["kind"] == "picture":
            md.append(f"- `{d['name']}` picture, {pos}: {d['alt']}")
        elif d["kind"] == "chart":
            md.append(f"- `{d['name']}` {d['chart_type']} chart, {pos}: categories {d['categories']}, series {d['series']}")
        elif d["kind"] == "table":
            md.append(f"- `{d['name']}` table {len(d['rows'])}x{len(d['rows'][0])}, {pos}: header {d['rows'][0]}")
json.dump(out, open(os.path.join(ROOT, "template", "slides.json"), "w"), indent=1, ensure_ascii=False)
open(os.path.join(ROOT, "guide", "slide-catalog.md"), "w").write("\n".join(md) + "\n")
print(len(out), "slides catalogued")
