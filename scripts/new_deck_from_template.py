#!/usr/bin/env python3
"""Make an empty, editable .pptx from the Hiller template.

The template is a .potx (PowerPoint template). python-pptx cannot open a
.potx directly, and the template also carries a few sample slides. This script
writes a normal .pptx that keeps every Hiller layout, the theme, fonts and
art, with the sample slides removed (or kept with --keep-samples), ready for
python-pptx: prs.slide_layouts gives the Hiller layouts by name.

Usage:
  python3 new_deck_from_template.py OUT.pptx [--template PATH] [--keep-samples]
"""
import argparse, os, re, shutil, sys, tempfile, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT = os.path.join(HERE, "..", "template", "hiller-template.potx")
TPL_CT = "application/vnd.openxmlformats-officedocument.presentationml.template.main+xml"
PRS_CT = "application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--template", default=DEFAULT)
    ap.add_argument("--keep-samples", action="store_true")
    a = ap.parse_args()
    tmp = tempfile.mkdtemp()
    with zipfile.ZipFile(a.template) as z:
        z.extractall(tmp)
    ct_path = os.path.join(tmp, "[Content_Types].xml")
    ct = open(ct_path, encoding="utf-8").read().replace(TPL_CT, PRS_CT)
    if not a.keep_samples:
        pres_path = os.path.join(tmp, "ppt", "presentation.xml")
        rels_path = os.path.join(tmp, "ppt", "_rels", "presentation.xml.rels")
        pres = open(pres_path, encoding="utf-8").read()
        rels = open(rels_path, encoding="utf-8").read()
        ids = re.findall(r'<p:sldId [^>]*r:id="(rId\d+)"[^>]*/>', pres)
        pres = re.sub(r"<p:sldIdLst>.*?</p:sldIdLst>", "", pres, flags=re.S)
        pres = re.sub(r'<p:sldId [^>]*/>', "", pres)
        for rid in ids:
            m = re.search(r'<Relationship [^>]*Id="%s"[^>]*/>' % rid, rels)
            if not m:
                continue
            target = re.search(r'Target="([^"]+)"', m.group(0)).group(1)
            rels = rels.replace(m.group(0), "")
            slide = os.path.normpath(os.path.join(tmp, "ppt", target))
            name = os.path.basename(slide)
            for p in (slide, os.path.join(os.path.dirname(slide), "_rels", name + ".rels")):
                if os.path.exists(p):
                    os.remove(p)
            ct = re.sub(r'<Override PartName="/ppt/slides/%s"[^>]*/>' % re.escape(name), "", ct)
        # sections reference slide ids; drop them with the slides
        pres = re.sub(r"<p14:sectionLst.*?</p14:sectionLst>", "", pres, flags=re.S)
        pres = re.sub(r'<p:ext uri="\{521415D9-36F7-43E2-AB2F-B90AF26B5E84\}">\s*</p:ext>', "", pres)
        open(pres_path, "w", encoding="utf-8").write(pres)
        open(rels_path, "w", encoding="utf-8").write(rels)
    open(ct_path, "w", encoding="utf-8").write(ct)
    if os.path.exists(a.out):
        os.remove(a.out)
    with zipfile.ZipFile(a.out, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(ct_path, "[Content_Types].xml")
        for root, _, files in os.walk(tmp):
            for f in files:
                full = os.path.join(root, f)
                arc = os.path.relpath(full, tmp).replace(os.sep, "/")
                if arc != "[Content_Types].xml":
                    z.write(full, arc)
    shutil.rmtree(tmp)
    print("Wrote", a.out)


if __name__ == "__main__":
    sys.exit(main())
