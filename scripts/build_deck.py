#!/usr/bin/env python3
"""Build a Hiller deck by copying slides from the official template and filling them in.

    python3 scripts/build_deck.py spec.json out.pptx

Run it from the root of the hiller-brand folder. spec.json looks like this
(see guide/powerpoint.md for every option, and guide/slide-catalog.md for slide keys and part names):

{"slides": [
  {"use": "cover",
   "text": {"Text 0": "DISTRICT MEETING", "Text 1": "Three Options on Every Call"},
   "pictures": {"Photo": "photos/technicians/dsc_4677.jpg"},
   "notes": "Speaker notes for this slide."},
  {"use": "title-text",
   "text": {"Text 2": "Why three options", "Text 3": ["First point", "Second point"]}},
  {"use": "chart-bar-takeaways",
   "charts": {"Column chart": {"categories": ["Before", "After"], "series": {"Average ticket": [400, 500]},
                               "number_format": "$#,##0"}},
   "delete": ["Text 24", "Text 25"]}
]}

A text value is a string (one paragraph), or a list (one paragraph per item). A paragraph whose
example shows two styled parts (written "a" + "b" in the catalog) takes a list of parts: ["Topic", "One line about it"].
The template's slides, logo, colors, fonts and locks come along untouched; only what the spec names changes.
"""
import copy, io, json, os, re, sys, zipfile
from lxml import etree
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.oxml.ns import qn

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, "template", "Hiller-PowerPoint-Template-2027.pptx")
CATALOG = os.path.join(ROOT, "template", "slides.json")
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
BANNED = {"—": "em dash"}
# template text that is often kept on purpose, so the leftover check skips it
KEEP_AS_IS = {"Agenda", "Thank you", "Plumbing", "Heating", "Cooling", "Electrical", "OUR VISION", "WHAT GUIDES US",
              "Care is Our Core Value\u2122", "Customers", "Employees", "Company", "Communities", "Vendors",
              "We\u2019re here to help", "Hiller at a glance", "WHAT WE DO", "Meet the team", "Before and after",
              "What customers are saying", "Key takeaways", "Do", "Don\u2019t"}


def fail(msg):
    sys.exit("build_deck: " + msg)



# ---------- text measurement with the real Hiller fonts (estimates whether text fits its box)
FONTS = os.path.join(ROOT, "assets", "fonts")
PX_PER_PT = 4 / 3          # the slide is 1280 px = 960 pt wide
EMU_PER_PX = 9525
_fonts = {}


def _font(rpr, size_pt):
    from PIL import ImageFont
    face = ""
    if rpr is not None:
        lat = rpr.find(qn("a:latin"))
        face = lat.get("typeface", "") if lat is not None else ""
    fam = "Aleo" if "aleo" in face.lower() else "Montserrat"
    b = rpr is not None and rpr.get("b") == "1"
    i = rpr is not None and rpr.get("i") == "1"
    style = {(False, False): "Regular", (True, False): "Bold", (False, True): "Italic", (True, True): "BoldItalic"}[(b, i)]
    key = (fam, style, size_pt)
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(os.path.join(FONTS, "%s-%s.ttf" % (fam, style)), max(1, round(size_pt * PX_PER_PT * 4)))
    return _fonts[key]


def _rstyle(r):
    rpr = r.find(qn("a:rPr"))
    size = int(rpr.get("sz", "1800")) / 100 if rpr is not None else 18
    spc = int(rpr.get("spc", "0")) / 100 if rpr is not None else 0
    cap = rpr is not None and rpr.get("cap") == "all"
    return rpr, size, spc, cap


def text_width(text, r):
    rpr, size, spc, cap = _rstyle(r)
    t = text.upper() if cap else text
    return _font(rpr, size).getlength(t) / 4 + spc * PX_PER_PT * len(t)


def _para_layout(p, avail_w):
    """Lines a paragraph wraps to, and its line height in px."""
    ppr = p.find(qn("a:pPr"))
    marl = int(ppr.get("marL", "0")) / EMU_PER_PX if ppr is not None else 0
    width = max(20, avail_w - marl)
    lines, cur, maxsz = 1, 0.0, 0
    for el in p:
        tag = el.tag.split("}")[1]
        if tag == "br":
            lines += 1; cur = 0.0; continue
        if tag != "r": continue
        _, size, _, _ = _rstyle(el); maxsz = max(maxsz, size)
        for tok in re.split(r"(\s+)", el.findtext(qn("a:t")) or ""):
            if not tok: continue
            w = text_width(tok, el)
            if tok.isspace():
                cur += w; continue
            if cur + w > width and cur > 0:
                lines += 1; cur = w
            else:
                cur += w
    if not maxsz:
        end = p.find(qn("a:endParaRPr")); maxsz = int(end.get("sz", "1800")) / 100 if end is not None else 18
    lh = maxsz * PX_PER_PT * 1.2
    if ppr is not None:
        ls = ppr.find(qn("a:lnSpc"))
        if ls is not None:
            pts, pct = ls.find(qn("a:spcPts")), ls.find(qn("a:spcPct"))
            if pts is not None: lh = int(pts.get("val")) / 100 * PX_PER_PT
            elif pct is not None: lh = maxsz * PX_PER_PT * 1.2 * int(pct.get("val")) / 100000
    def gap(tag):
        if ppr is None: return 0
        g = ppr.find(qn(tag))
        if g is None: return 0
        pts = g.find(qn("a:spcPts"))
        return int(pts.get("val")) / 100 * PX_PER_PT if pts is not None else 0
    return lines, lh, gap("a:spcBef"), gap("a:spcAft")


def box_fit(shape):
    """(needed height px, box height px, avail width px) for a text shape."""
    body = shape.text_frame._txBody
    bpr = body.find(qn("a:bodyPr"))
    ins = lambda k, d: int(bpr.get(k, d)) / EMU_PER_PX if bpr is not None else int(d) / EMU_PER_PX
    avail_w = shape.width / EMU_PER_PX - ins("lIns", "91440") - ins("rIns", "91440")
    box_h = shape.height / EMU_PER_PX - ins("tIns", "45720") - ins("bIns", "45720")
    need = 0.0
    for k, p in enumerate(body.findall(qn("a:p"))):
        lines, lh, before, after = _para_layout(p, avail_w)
        need += lines * lh + (before if k else 0) + after
    return need, box_h, avail_w


def _scale_text(shape, k):
    """Scale every font size and point-based spacing in a text box by k (from the template's sizes)."""
    body = shape.text_frame._txBody
    for el in body.iter():
        tag = el.tag.split("}")[1]
        if tag in ("rPr", "endParaRPr", "defRPr") and el.get("sz"):
            base = int(el.get("_base_sz") or el.get("sz")); el.set("_base_sz", str(base))
            el.set("sz", str(int(round(base * k / 50.0)) * 50))       # half-point steps
        elif tag == "spcPts" and el.getparent().tag.split("}")[1] in ("lnSpc", "spcBef", "spcAft"):
            base = int(el.get("_base_val") or el.get("val")); el.set("_base_val", str(base))
            el.set("val", str(int(round(base * k))))
    for el in body.iter():
        for a in ("_base_sz", "_base_val"):
            if a in el.attrib: pass


def autosize(slide, shape):
    """Make body text easy to read on a screen: extend the box into empty space below it, then size the text up
    to fill it. Headlines and one-line labels keep their designed size."""
    body = shape.text_frame._txBody
    runs = list(body.iter(qn("a:r")))
    if not runs: return
    sizes = [_rstyle(r)[1] for r in runs]
    faces = {(r.find(qn("a:rPr")).find(qn("a:latin")).get("typeface", "") if r.find(qn("a:rPr")) is not None and r.find(qn("a:rPr")).find(qn("a:latin")) is not None else "") for r in runs}
    if max(sizes) > 22 or any("aleo" in f.lower() for f in faces) and len(body.findall(qn("a:p"))) == 1:
        return                                   # headlines, big numbers, single-line Aleo headings
    if any(_rstyle(r)[3] for r in runs) or max(sizes) < 9:
        return                                   # caps eyebrows and fine print
    x0, x1 = shape.left, shape.left + shape.width
    y0, y1 = shape.top, shape.top + shape.height
    limit = 640 * EMU_PER_PX                     # keep clear of the logo
    inside_card = False
    for o in slide.shapes:
        if o._element is shape._element or (o.width >= 1270 * EMU_PER_PX and o.height >= 715 * EMU_PER_PX): continue
        ox0, ox1, oy0, oy1 = o.left, o.left + o.width, o.top, o.top + o.height
        if ox0 <= x0 and ox1 >= x1 and oy0 <= y0 and oy1 >= y1:          # a card around the box
            limit = min(limit, oy1 - 24 * EMU_PER_PX); inside_card = True
        elif ox0 < x1 and ox1 > x0 and oy0 >= y1 - 2 * EMU_PER_PX:      # something below, in the same column
            limit = min(limit, oy0 - 16 * EMU_PER_PX)
    if limit > y1:
        shape.height = int(limit - y0)
    cap = 20 if inside_card else 28
    # keep the hierarchy: body text never outgrows the heading right above it in the same column
    for o in slide.shapes:
        if o._element is shape._element or not o.has_text_frame or not o.text_frame.text.strip(): continue
        if o.left < x1 and o.left + o.width > x0 and 0 <= y0 - (o.top + o.height) <= 40 * EMU_PER_PX:
            hs = [_rstyle(r)[1] for r in o.text_frame._txBody.iter(qn("a:r"))]
            if hs: cap = min(cap, max(hs) - 2)
    best = 1.0
    k = 1.05
    while k <= 1.6 and max(sizes) * k <= cap:
        _scale_text(shape, k)
        need, have, _ = box_fit(shape)
        if need > have * 0.92: break
        best = k; k += 0.05
    _scale_text(shape, best)
    for el in body.iter():
        el.attrib.pop("_base_sz", None); el.attrib.pop("_base_val", None)
    # still lots of room: spread the paragraphs out so a short list fills its area instead of huddling at the top
    paras = [p for p in body.findall(qn("a:p")) if para_text(p).strip()]
    need, have, _ = box_fit(shape)
    if len(paras) > 1 and need < have * 0.7:
        size_pt = max(_rstyle(r)[1] for r in body.iter(qn("a:r")))
        extra_pt = min((have * 0.75 - need) / (len(paras) - 1) / PX_PER_PT, size_pt * 0.9)
        for p in paras[1:]:
            ppr = p.find(qn("a:pPr"))
            if ppr is None:
                ppr = p.makeelement(qn("a:pPr"), {}); p.insert(0, ppr)
            bef = ppr.find(qn("a:spcBef"))
            if bef is None:
                bef = ppr.makeelement(qn("a:spcBef"), {})
                ls = ppr.find(qn("a:lnSpc"))
                (ls.addnext(bef) if ls is not None else ppr.insert(0, bef))
            pts = bef.find(qn("a:spcPts"))
            cur = int(pts.get("val")) if pts is not None else 0
            for c in list(bef): bef.remove(c)
            el = bef.makeelement(qn("a:spcPts"), {"val": str(int(cur + extra_pt * 100))}); bef.append(el)


# ---------- step 1: copy template slides at the package level (handles using one layout more than once)
def prepare_package(order):
    """order: template slide numbers (1-based) in output order. Returns pptx bytes holding exactly those slides."""
    z = zipfile.ZipFile(TEMPLATE)
    files = {n: z.read(n) for n in z.namelist()}
    pres = files["ppt/presentation.xml"].decode()
    prels = files["ppt/_rels/presentation.xml.rels"].decode()
    ct = files["[Content_Types].xml"].decode()
    rid_target = dict(re.findall(r'Id="(rId\d+)"[^>]*Target="(slides/slide\d+\.xml)"', prels))
    rid_target.update({k: v for v, k in re.findall(r'Target="(slides/slide\d+\.xml)"[^>]*Id="(rId\d+)"', prels)})
    sld = re.findall(r'<p:sldId id="(\d+)" r:id="(rId\d+)"/>', pres)
    tmpl = [rid_target[r] for _, r in sld]          # template slide n -> part path
    if max(order) > len(tmpl):
        fail("template slide %d does not exist" % max(order))
    next_id = max(int(i) for i, _ in sld) + 1
    next_rid = max(int(x) for x in re.findall(r'Id="rId(\d+)"', prels)) + 1
    slide_no = max(int(x) for x in re.findall(r"ppt/slides/slide(\d+)\.xml$", "\n".join(files), re.M)) + 1
    chart_no = max([int(x) for x in re.findall(r"ppt/charts/chart(\d+)\.xml$", "\n".join(files), re.M)] + [0]) + 1
    emb_no = 1000
    used, new_ids, new_rels = set(), [], []
    for n in order:
        part = tmpl[n - 1]
        if part not in used:
            used.add(part)
            rid = [r for r, t in rid_target.items() if t == part][0]
            new_ids.append('<p:sldId id="%d" r:id="%s"/>' % (next_id, rid)); next_id += 1
            continue
        # duplicate: new slide part, rels without notes, charts cloned so each copy has its own data
        src = "ppt/" + part
        dst = "ppt/slides/slide%d.xml" % slide_no; slide_no += 1
        files[dst] = files[src]
        rels = files[src.replace("slides/", "slides/_rels/") + ".rels"].decode()
        rels = re.sub(r'<Relationship [^>]*notesSlide[^>]*/>', "", rels)
        for m in re.findall(r'Target="\.\./charts/(chart\d+\.xml)"', rels):
            cnew = "chart%d.xml" % chart_no; chart_no += 1
            files["ppt/charts/" + cnew] = files["ppt/charts/" + m]
            crels = files["ppt/charts/_rels/%s.rels" % m].decode()
            for e in re.findall(r'Target="\.\./embeddings/([^"]+)"', crels):
                ext = e.rsplit(".", 1)[1]; enew = "Hiller_chart_data_%d.%s" % (emb_no, ext); emb_no += 1
                files["ppt/embeddings/" + enew] = files["ppt/embeddings/" + e]
                crels = crels.replace("../embeddings/" + e, "../embeddings/" + enew)
            files["ppt/charts/_rels/%s.rels" % cnew] = crels.encode()
            rels = rels.replace("../charts/" + m, "../charts/" + cnew)
            ct = ct.replace("</Types>", '<Override PartName="/ppt/charts/%s" ContentType="application/vnd.openxmlformats-officedocument.drawingml.chart+xml"/></Types>' % cnew)
        files[dst.replace("slides/", "slides/_rels/") + ".rels"] = rels.encode()
        ct = ct.replace("</Types>", '<Override PartName="/%s" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/></Types>' % dst)
        rid = "rId%d" % next_rid; next_rid += 1
        new_rels.append('<Relationship Id="%s" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="%s"/>' % (rid, dst[4:]))
        new_ids.append('<p:sldId id="%d" r:id="%s"/>' % (next_id, rid)); next_id += 1
    # drop slides the deck does not use, keep the chosen ones in the chosen order
    for r, t in rid_target.items():
        if t not in used:
            prels = re.sub(r'<Relationship [^>]*Id="%s"[^>]*/>' % r, "", prels)
    prels = prels.replace("</Relationships>", "".join(new_rels) + "</Relationships>")
    pres = re.sub(r"<p:sldIdLst>.*?</p:sldIdLst>", "<p:sldIdLst>" + "".join(new_ids) + "</p:sldIdLst>", pres, flags=re.S)
    pres = re.sub(r'<p:ext uri="\{521415D9-36F7-43E2-AB2F-B90AF26B5E84\}">.*?</p:ext>', "", pres, flags=re.S)  # sections
    files["ppt/presentation.xml"] = pres.encode()
    files["ppt/_rels/presentation.xml.rels"] = prels.encode()
    files["[Content_Types].xml"] = ct.encode()
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as out:
        out.writestr("[Content_Types].xml", files.pop("[Content_Types].xml"))
        for n, b in files.items():
            out.writestr(n, b)
    return buf.getvalue()


# ---------- step 2: fill text, pictures, charts and tables
def run_groups(p):
    """Runs of a paragraph grouped into styled parts: a part ends at a line break or a change of style."""
    groups, cur, key = [], [], None
    for el in p:
        tag = el.tag.split("}")[1]
        if tag == "r":
            rpr = el.find(qn("a:rPr"))
            k = re.sub(rb"\s", b"", etree.tostring(rpr)) if rpr is not None else b""
            if cur and k != key:
                groups.append(cur); cur = []
            cur.append(el); key = k
        elif tag == "br":
            if cur: groups.append(cur); cur = []
            key = None
    if cur: groups.append(cur)
    return groups


def para_text(p):
    return "".join(t.text or "" for t in p.iter(qn("a:t")))


def fill_paragraph(p, parts):
    groups = run_groups(p)
    if not groups:
        r = p.makeelement(qn("a:r"), {}); t = r.makeelement(qn("a:t"), {}); r.append(t)
        end = p.find(qn("a:endParaRPr"))
        (end.addprevious(r) if end is not None else p.append(r)); groups = [[r]]
    if len(parts) > len(groups):
        parts = parts[:len(groups) - 1] + [" ".join(parts[len(groups) - 1:])]
    for i, g in enumerate(groups):
        if i < len(parts):
            g[0].find(qn("a:t")).text = parts[i]
            for extra in g[1:]: p.remove(extra)
        else:
            prev = g[0].getprevious()
            if prev is not None and prev.tag == qn("a:br"): p.remove(prev)
            for r in g: p.remove(r)
    # a line break left dangling at the end
    kids = [c for c in p if c.tag in (qn("a:r"), qn("a:br"))]
    while kids and kids[-1].tag == qn("a:br"):
        p.remove(kids.pop())


def para_signature(p):
    ppr = p.find(qn("a:pPr")); r = p.find(qn("a:r"))
    rpr = r.find(qn("a:rPr")) if r is not None else None
    sig = (etree.tostring(ppr) if ppr is not None else b"") + (etree.tostring(rpr) if rpr is not None else b"")
    return re.sub(rb"\s", b"", sig)


def box_styles(body):
    """(models, styles, is_list, follow). models = example paragraphs with text; styles = their distinct looks,
    the first item's look first. For a list (two examples share a look), later items default to styles[follow],
    the look most of the later examples use; other looks (sub-points) are picked on purpose."""
    paras = body.findall(qn("a:p"))
    models = [p for p in paras if para_text(p).strip()] or paras
    sigs = [para_signature(p) for p in models]
    is_list = len(set(sigs)) < len(sigs)
    rest = sigs[1:] or sigs
    common = max(set(rest), key=lambda g: (rest.count(g), -rest.index(g)))
    order = [sigs[0]] + ([common] if common != sigs[0] else [])
    for g in sigs:
        if g not in order: order.append(g)
    styles = [models[sigs.index(g)] for g in order]
    return models, styles, is_list, order.index(common)


def fill_text(shape, value, where):
    body = shape.text_frame._txBody
    paras = body.findall(qn("a:p"))
    models, styles, is_list, follow = box_styles(body)
    items = value if isinstance(value, list) else [value]
    new = []
    for i, item in enumerate(items):
        style = None
        if isinstance(item, dict):
            style = item.get("style"); item = item.get("text", "")
            if style is not None and not 1 <= style <= len(styles):
                fail("%s: %s has styles 1 to %d, not %r" % (where, shape.name, len(styles), style))
        parts = item if isinstance(item, list) else [item]
        parts = [str(x) for x in parts]
        for x in parts:
            for ch, nm in BANNED.items():
                if ch in x: fail("%s: %s has an %s; rewrite without it: %r" % (where, shape.name, nm, x))
        if style is not None: model = styles[style - 1]
        elif is_list: model = styles[0] if i == 0 else styles[follow]
        else: model = models[min(i, len(models) - 1)]
        p = copy.deepcopy(model)
        fill_paragraph(p, parts)
        new.append(p)
    anchor = paras[0]
    for p in new: anchor.addprevious(p)
    for p in paras: body.remove(p)


def fill_picture(slide, shape, value, where):
    if isinstance(value, str): value = {"file": value}
    f = value["file"]
    tries = [f] if os.path.isabs(f) else [os.path.join(ROOT, f), os.path.join(ROOT, "photos", f), f]
    path = next((t for t in tries if os.path.exists(t)), f)   # "photos/x/y.jpg", "x/y.jpg" as in photos.json, or a given file
    if not os.path.exists(path): fail("%s: picture file not found: %s" % (where, f))
    part, rid = slide.part.get_or_add_image_part(path)
    blip = shape._element.xpath("./p:blipFill/a:blip")[0]
    blip.set(qn("r:embed"), rid)
    for ext in blip.findall(qn("a:extLst")): blip.remove(ext)
    iw, ih = part.image.size
    fx, fy = value.get("focus", [0.5, 0.5])
    shape.crop_left = shape.crop_right = shape.crop_top = shape.crop_bottom = 0
    ir, fr = iw / ih, shape.width / shape.height
    if ir > fr:      # image wider than frame: trim the sides around the focus point
        keep = fr / ir; left = min(max(fx - keep / 2, 0), 1 - keep)
        shape.crop_left, shape.crop_right = left, 1 - keep - left
    elif ir < fr:    # image taller: trim top and bottom
        keep = ir / fr; top = min(max(fy - keep / 2, 0), 1 - keep)
        shape.crop_top, shape.crop_bottom = top, 1 - keep - top
    if value.get("alt"):
        shape._element.xpath("./p:nvPicPr/p:cNvPr")[0].set("descr", value["alt"])


def fill_chart(shape, value, where):
    cd = CategoryChartData(number_format=value.get("number_format", "General"))
    cd.categories = value["categories"]
    for name, vals in value["series"].items():
        if len(vals) != len(value["categories"]):
            fail("%s: chart series %r has %d values for %d categories" % (where, name, len(vals), len(value["categories"])))
        cd.add_series(name, vals)
    shape.chart.replace_data(cd)
    ch = shape.chart
    if "BAR" in str(ch.chart_type) or "COLUMN" in str(ch.chart_type):
        vals = [v for vs in value["series"].values() for v in vs if v is not None]
        if vals and min(vals) >= 0:
            ch.value_axis.minimum_scale = 0   # bars start at zero, so differences are not exaggerated
    fmt = value.get("number_format")
    if fmt:   # axis and data labels follow the data's number format
        for nf in shape.chart._chartSpace.iter("{http://schemas.openxmlformats.org/drawingml/2006/chart}numFmt"):
            if nf.get("sourceLinked") == "1": nf.set("formatCode", fmt)


def fill_table(shape, rows, where):
    tbl = shape.table
    trs = tbl._tbl.findall(qn("a:tr"))
    ncols = len(tbl.columns)
    for r in rows:
        if len(r) != ncols: fail("%s: table %s needs %d cells per row" % (where, shape.name, ncols))
    while len(trs) < len(rows):            # add rows styled like the last body row
        model = trs[-2] if len(trs) > 2 else trs[-1]
        new = copy.deepcopy(model); trs[-1].addprevious(new) if len(trs) > 2 else trs[-1].addnext(new)
        trs = tbl._tbl.findall(qn("a:tr"))
    while len(trs) > len(rows):            # drop surplus body rows, keep the last (total) row style
        victim = trs[-2] if len(trs) > 2 else trs[-1]
        tbl._tbl.remove(victim); trs = tbl._tbl.findall(qn("a:tr"))
    for tr, row in zip(trs, rows):
        for tc, val in zip(tr.findall(qn("a:tc")), row):
            ps = tc.findall(".//" + qn("a:p"))
            if ps:
                fill_paragraph(ps[0], [str(val)])
                for extra in ps[1:]: extra.getparent().remove(extra)


def main(spec_path, out_path):
    spec = json.load(open(spec_path))
    cat = {s["key"]: s for s in json.load(open(CATALOG))}
    slides = spec["slides"] if isinstance(spec, dict) else spec
    for i, s in enumerate(slides, 1):
        if s.get("use") not in cat:
            fail("slide %d: unknown key %r. Keys: %s" % (i, s.get("use"), ", ".join(cat)))
    order = [cat[s["use"]]["template_slide"] for s in slides]
    prs = Presentation(io.BytesIO(prepare_package(order)))
    examples = {}
    for i, (slide, s) in enumerate(zip(prs.slides, slides), 1):
        where = "slide %d (%s)" % (i, s["use"])
        shapes = {sh.name: sh for sh in slide.shapes}
        for kind in ("text", "pictures", "charts", "tables", "move"):
            for name in s.get(kind, {}):
                if name not in shapes:
                    fail("%s: no part named %r. Parts: %s" % (where, name, ", ".join(shapes)))
                if "(locked)" in name: fail("%s: %s is locked brand art; leave it" % (where, name))
        for name, v in s.get("text", {}).items(): fill_text(shapes[name], v, where)
        for name, v in s.get("pictures", {}).items(): fill_picture(slide, shapes[name], v, where)
        for name, v in s.get("charts", {}).items(): fill_chart(shapes[name], v, where)
        for name, v in s.get("tables", {}).items(): fill_table(shapes[name], v, where)
        for name, box in s.get("move", {}).items():   # pixels on the 1280 x 720 slide
            sh = shapes[name]
            for k, attr in (("x", "left"), ("y", "top"), ("w", "width"), ("h", "height")):
                if k in box: setattr(sh, attr, int(box[k] * EMU_PER_PX))
        for name in s.get("delete", []):
            if name not in shapes: fail("%s: cannot delete %r, no such part" % (where, name))
            if "(locked)" in name: fail("%s: %s is locked brand art; leave it" % (where, name))
            el = shapes[name]._element; el.getparent().remove(el)
        if s.get("autosize", True):
            for sh in slide.shapes:
                if sh.has_text_frame and sh.name in s.get("text", {}) and sh.name not in s.get("move", {}):
                    autosize(slide, sh)
        # speaker notes: the template's notes are instructions, so replace them
        if slide.has_notes_slide or s.get("notes"):
            slide.notes_slide.notes_text_frame.text = s.get("notes", "")
        for part in cat[s["use"]]["parts"]:
            if part["kind"] == "text":
                examples.setdefault(i, []).append((part["name"], part["example"]))
    fit, design = [], []
    for i, (slide, s) in enumerate(zip(prs.slides, slides), 1):
        for sh in slide.shapes:
            if sh.has_text_frame and sh.name in s.get("text", {}):
                need, have, _ = box_fit(sh)
                if need > have + 1.5:
                    fit.append("slide %d %s: needs about %d px of height, the box has %d. Shorten it." % (i, sh.name, need, have))
                elif have > 150 and need < have * 0.35 and not any(x.has_chart for x in slide.shapes):
                    design.append("slide %d (%s) %s: the text fills only %d%% of its box, so the slide will look empty. "
                                  "Add substance or choose a layout made for less text (see \"Make it look good\")."
                                  % (i, s["use"], sh.name, round(100 * need / have)))
    # layout variety and photo reuse
    uses = [s["use"] for s in slides]
    text_only = [i + 1 for i, u in enumerate(uses) if cat[u].get("text_only")]
    if len(text_only) > 1:
        design.append("slides %s use text-only layouts. Keep it to one per deck: use icon-features, timeline, process-photo, "
                      "text-photo, big-numbers or statement instead." % ", ".join(map(str, text_only)))
    import hashlib
    seen_photo = {}
    for i, slide in enumerate(prs.slides, 1):
        for sh in slide.shapes:
            if sh.shape_type == 13 and "logo" not in sh.name.lower() and "(locked)" not in sh.name and sh.width > 200 * EMU_PER_PX:
                h = hashlib.sha1(sh.image.blob).hexdigest()
                if h in seen_photo and seen_photo[h] != i:
                    design.append("slides %d and %d show the same photo. Use each photo once per deck." % (seen_photo[h], i))
                seen_photo.setdefault(h, i)
    prs.save(out_path)
    # report anything still showing template example text
    check = Presentation(out_path)
    leftovers = []
    for i, slide in enumerate(check.slides, 1):
        names = {sh.name: sh for sh in slide.shapes}
        for name, ex in examples.get(i, []):
            sh = names.get(name)
            if sh is None or not sh.has_text_frame: continue
            ex_first = ex[0] if isinstance(ex, list) else ex
            ex_first = ex_first[0] if isinstance(ex_first, list) else ex_first
            if not ex_first or ex_first.strip().isdigit() or ex_first.strip().lower() in {k.lower() for k in KEEP_AS_IS}: continue
            if ex_first.strip() in [pp.text.strip() for pp in sh.text_frame.paragraphs]:
                leftovers.append("slide %d %s: %r" % (i, name, sh.text_frame.text[:60]))
    print("Built %s with %d slides." % (out_path, len(check.slides)))
    if design:
        print("Design checks (fix these so the deck looks designed, not like a document):")
        for l in design: print("  " + l)
    if fit:
        print("Text that probably will not fit (fix before handing over):")
        for l in fit: print("  " + l)
    if leftovers:
        print("Still showing the template's example text. Replace or delete it, unless you meant to keep it (like \"Agenda\"):")
        for l in leftovers: print("  " + l)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
