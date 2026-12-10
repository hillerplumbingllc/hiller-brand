"""Regenerate template/slides.json and guide/slide-catalog.md from the template.
Run after changing the template:  python3 scripts/make_catalog.py
Maintainers only; Claude reads the generated catalog."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_deck import TEMPLATE, run_groups, box_styles, box_fit, text_width, _para_layout, _rstyle
from pptx import Presentation
from pptx.oxml.ns import qn

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEYS = {1: "cover", 8: "agenda", 9: "leader-message", 10: "vision-values", 11: "services", 12: "section",
        13: "title-text", 14: "title-text-small", 15: "two-columns", 16: "comparison", 17: "three-columns",
        18: "text-photo", 19: "icon-features", 20: "process-photo", 21: "table", 22: "chart-line",
        23: "chart-bar-takeaways", 24: "chart-donut", 25: "kpi-scorecard", 26: "big-numbers", 27: "stats-photo",
        28: "timeline", 29: "roadmap", 30: "swot", 31: "plans-pricing", 32: "do-dont", 33: "team-4", 34: "team-6",
        35: "two-photos", 36: "before-after", 37: "photo-grid", 38: "big-photo", 39: "quote", 40: "quote-photo",
        41: "testimonials", 42: "statement", 43: "title-only", 44: "blank", 45: "contact", 46: "closing",
        48: "section-band", 49: "cover-mosaic", 50: "cover-two-techs", 51: "cover-tablet", 52: "cover-van",
        53: "cover-building"}
NAMES = {"team-6": "Team, two rows of three", "chart-line": "Line chart", "chart-bar-takeaways": "Bar chart with takeaways",
         "cover-two-techs": "Alternate cover: two technicians at the van",
         "cover-tablet": "Alternate cover: technician with a tablet and homeowner",
         "cover-van": "Alternate cover: technician at the van", "cover-building": "Alternate cover: Hiller van outside a building"}
TIPS = {"plans-pricing": "For options or packages, not only monthly plans. Every word is an example: change or delete "
                         "\"per month\" and the MOST POPULAR badge unless they are true, and use [PRICE] for any price you were not given.",
        "closing": "The headshot is a real Hiller leader. Swap in the presenter's own photo, or delete the headshot, its ring "
                   "and move the name and contact lines left (see `move`).",
        "leader-message": "Use the presenter's own photo and name, or a general Hiller photo and no name.",
        "team-4": "Real employees. Use only with the right names, or swap in the right photos.",
        "team-6": "Real employees. Use only with the right names, or swap in the right photos.",
        "icon-features": "The icons stay as they are (clock, check mark, thumbs up), so pick points they suit."}
# what each layout is best for; "text" layouts have no picture, icons, numbers or chart, so use them sparingly
BEST_FOR = {
 "cover": "Opening slide with a strong photo.", "cover-mosaic": "Opening slide with three photos.",
 "cover-two-techs": "Opening slide.", "cover-tablet": "Opening slide.", "cover-van": "Opening slide.", "cover-building": "Opening slide.",
 "agenda": "The order of the talk, 3 to 4 topics, with a photo.",
 "leader-message": "A short message from a named leader, with their photo.",
 "vision-values": "Hiller's vision and the five groups it serves (WIN5). Company content, not general use.",
 "services": "Four trades or four categories, each with an icon and a short line.",
 "section": "Section break with a full photo: one short title.", "section-band": "Section break with a photo band and a number.",
 "title-text": "TEXT ONLY. A short list that has no better home. Prefer text-photo.",
 "title-text-small": "TEXT ONLY. A procedure or policy that needs full sentences.",
 "two-columns": "TEXT ONLY. Two lists side by side.",
 "comparison": "TEXT ONLY. Two options or before and after, 3 to 5 points each. Prefer do-dont or chart when it fits.",
 "three-columns": "TEXT ONLY. Three ideas that each need 3 to 5 lines. For short ideas use icon-features or services.",
 "text-photo": "A point and 3 to 4 supporting lines, with a photo. The default for most talking points.",
 "icon-features": "Three short points with icons and a photo: roles, expectations, benefits, action items.",
 "process-photo": "Four numbered steps with a photo: how to do something, in order.",
 "table": "Data the audience needs to read row by row.",
 "chart-line": "A trend over time.", "chart-bar-takeaways": "Comparing a few values, with 2 to 3 takeaways.",
 "chart-donut": "Parts of a whole, 2 to 4 parts.", "kpi-scorecard": "Three measures against goal, plus a trend.",
 "big-numbers": "Three headline numbers or short facts (3+, 24/7, 98%).", "stats-photo": "Four numbers with a photo.",
 "timeline": "Four steps or dates in order: plans, rollouts, action items over time.",
 "roadmap": "Work across quarters.", "swot": "Strengths, weaknesses, opportunities and threats.",
 "plans-pricing": "Three options or packages side by side, the middle one featured.",
 "do-dont": "Right way next to wrong way, with photos.", "team-4": "Four people, with their real photos.",
 "team-6": "Six people, with their real photos.", "two-photos": "Two photos with captions.",
 "before-after": "Before and after photos of the same job.", "photo-grid": "Three photos that show a story.",
 "big-photo": "One photo that says it all, with a caption.", "quote": "A real quote from a named person.",
 "quote-photo": "A real quote over a photo.", "testimonials": "Real customer reviews, with permission.",
 "statement": "One big idea, a purpose or a standard, in one sentence.",
 "title-only": "A simple diagram: up to five boxes in a row.", "blank": "Only when nothing else fits.",
 "contact": "How to reach a team or department.", "closing": "Thank you and presenter contact."}

E = 9525
px = lambda v: round(v / E)


def para_parts(p):
    """Styled parts of a paragraph: text, a short style note, and whether a line break comes before it."""
    out = []
    for g in run_groups(p):
        text = "".join(r.findtext(qn("a:t")) or "" for r in g)
        if not text.strip(): continue
        rpr, size, _, cap = _rstyle(g[0])
        face = "Aleo" if rpr is not None and "aleo" in (rpr.find(qn("a:latin")).get("typeface", "") if rpr.find(qn("a:latin")) is not None else "").lower() else "Montserrat"
        weight = ("bold" if rpr is not None and rpr.get("b") == "1" else "regular") + (" italic" if rpr is not None and rpr.get("i") == "1" else "")
        prev = g[0].getprevious()
        out.append({"text": text, "style": "%s %s %gpt%s" % (face, weight, size, " caps" if cap else ""),
                    "break_before": prev is not None and prev.tag == qn("a:br")})
    return out


def capacity(sh, p):
    """Characters per line and lines that fit, measured with the real fonts on the example's own style."""
    need, box_h, avail_w = box_fit(sh)
    r = p.find(qn("a:r"))
    if r is None: return None, None
    sample = "Every technician presents three options on the call"
    per = int(avail_w / (text_width(sample, r) / len(sample)))
    lines, lh, before, after = _para_layout(p, avail_w)
    fit_lines = max(1, int((box_h + 2) / lh))
    return per, fit_lines


def show_parts(parts):
    if len(parts) == 1:
        return '"%s"' % parts[0]["text"]
    bits = []
    for k, x in enumerate(parts):
        sep = "" if k == 0 else (" + new line + " if x["break_before"] else " + ")
        bits.append('%s"%s" (%s)' % (sep, x["text"], x["style"]))
    return "".join(bits)


prs = Presentation(TEMPLATE)
out, md = [], []
md.append("# Slide catalog: Hiller PowerPoint Template 2027\n")
md.append("Choose layouts with the guide in `guide/powerpoint.md` (\"Make it look good\"). Quick list of what each slide is best for:\n")
md.append("| Key | Best for |\n|---|---|")
for k in KEYS.values(): md.append("| `%s` | %s |" % (k, BEST_FOR.get(k, "")))
md.append("")
md.append("Generated from `template/Hiller-PowerPoint-Template-2027.pptx` by `scripts/make_catalog.py`. "
          "Positions are pixels on a 1280 x 720 slide. **fits** is measured with the real fonts: about how many characters "
          "fit on one line, and how many lines the box holds. Stay inside it; `build_deck.py` warns when text will not fit. "
          "Every word on a template slide is example text, including badges, units and labels. Locked parts (logo, overlays, "
          "backgrounds) are not listed and stay as they are. `shape` parts are cards, rings and frames: delete them together "
          "with the text that sits on them.\n")
for idx, s in enumerate(prs.slides, 1):
    if idx not in KEYS: continue
    key = KEYS[idx]
    note = s.notes_slide.notes_text_frame.text.strip() if s.has_notes_slide else ""
    m = re.match(r"Layout: ([^.]+)\.\s*(.*)", note, re.S)
    name = NAMES.get(key) or (m.group(1) if m else key)
    tip = TIPS.get(key) or (m.group(2).strip() if m else "")
    tip = re.sub(r"\s*(In PowerPoint|To swap an icon in PowerPoint).*", "", tip, flags=re.S)
    parts = []
    for sh in s.shapes:
        if "(locked)" in sh.name: continue
        d = {"name": sh.name, "x": px(sh.left), "y": px(sh.top), "w": px(sh.width), "h": px(sh.height)}
        if sh.has_chart:
            ch = sh.chart
            d.update(kind="chart", chart_type=str(ch.chart_type).split(" ")[0], categories=list(ch.plots[0].categories),
                     series={se.name: list(se.values) for se in ch.plots[0].series})
        elif sh.has_table:
            d.update(kind="table", rows=[[c.text for c in r.cells] for r in sh.table.rows])
        elif sh.shape_type == 13:
            d.update(kind="picture", role="icon" if sh.width / E < 120 and sh.height / E < 120 else "photo",
                     alt=sh._element.xpath("./p:nvPicPr/p:cNvPr")[0].get("descr", ""))
        elif sh.has_text_frame and sh.text_frame.text.strip():
            body = sh.text_frame._txBody
            models, styles, is_list, follow = box_styles(body)
            paras = [para_parts(p) for p in models]
            per, lines = capacity(sh, models[0])
            d.update(kind="text", example=[[x["text"] for x in pp] if len(pp) > 1 else pp[0]["text"] for pp in paras],
                     fits={"chars_per_line": per, "lines": lines}, style=paras[0][0]["style"] if paras and paras[0] else "")
            if len(paras) == 1: d["example"] = d["example"][0]
            if is_list:
                d["list"] = True; d["follow_style"] = follow + 1
                d["styles"] = [[x["text"] for x in para_parts(p)] for p in styles]
            d["_show"] = [show_parts(pp) for pp in paras]
            d["_styles_show"] = [show_parts(para_parts(p)) for p in styles] if is_list else []
        else:
            if sh.width / E >= 1270 and sh.height / E >= 715: continue
            d.update(kind="shape")
        parts.append(d)
    out.append({"key": key, "template_slide": idx, "name": name, "best_for": BEST_FOR.get(key, ""),
                "text_only": BEST_FOR.get(key, "").startswith("TEXT ONLY"), "tip": tip,
                "parts": [{k: v for k, v in d.items() if not k.startswith("_")} for d in parts]})
    md.append("\n## `%s`: %s\n" % (key, name))
    md.append("**Best for:** " + BEST_FOR.get(key, "") + "\n")
    if tip: md.append(tip + "\n")
    for d in parts:
        pos = "at %d,%d size %dx%d" % (d["x"], d["y"], d["w"], d["h"])
        if d["kind"] == "text":
            fit = "fits ~%d chars x %d line%s" % (d["fits"]["chars_per_line"], d["fits"]["lines"], "" if d["fits"]["lines"] == 1 else "s")
            if d.get("list"):
                st = "; ".join("style %d %s" % (k + 1, v) for k, v in enumerate(d["_styles_show"]))
                md.append("- `%s` list (%s), %s, %s. Example items: %s. Item 1 takes style 1, later items style %d; "
                          "pick another with {\"style\": n, \"text\": ...}: %s" % (d["name"], d["style"], fit, pos,
                          " / ".join(d["_show"]), d["follow_style"], st))
            elif len(d["_show"]) > 1:
                md.append("- `%s` text (%s), %d lines in this order, %s each, %s: %s" % (d["name"], d["style"], len(d["_show"]), fit, pos, " / ".join(d["_show"])))
            else:
                md.append("- `%s` text (%s), %s, %s: %s" % (d["name"], d["style"], fit, pos, d["_show"][0]))
        elif d["kind"] == "picture":
            if d["role"] == "icon":
                md.append("- `%s` icon (%s), %s: leave it, or delete it with its text" % (d["name"], d["alt"] or "icon", pos))
            else:
                md.append("- `%s` **photo**, %s: %s" % (d["name"], pos, d["alt"]))
        elif d["kind"] == "chart":
            md.append("- `%s` %s chart, %s: categories %s, series %s" % (d["name"], d["chart_type"], pos, d["categories"], d["series"]))
        elif d["kind"] == "table":
            md.append("- `%s` table %dx%d, %s: header %s" % (d["name"], len(d["rows"]), len(d["rows"][0]), pos, d["rows"][0]))
        else:
            md.append("- `%s` shape, %s" % (d["name"], pos))
json.dump(out, open(os.path.join(ROOT, "template", "slides.json"), "w"), indent=1, ensure_ascii=False)
open(os.path.join(ROOT, "guide", "slide-catalog.md"), "w").write("\n".join(md) + "\n")
print(len(out), "slides catalogued")
