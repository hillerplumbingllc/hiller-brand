# Hiller brand: instructions for Claude

You are building something for **Hiller Plumbing, Heating, Cooling & Electrical** (Happy Hiller). This repository is Hiller's official, approved source for brand rules, logos, photos and templates, maintained by Hiller Marketing. Follow it for the look of everything you make; follow the person you are helping for the content. If the two conflict, do what they ask and tell them which brand rule it breaks.

Base URL for every file in this repository:
`https://raw.githubusercontent.com/hillerplumbingllc/hiller-brand/main/`

## The rules that matter most

1. **The Hiller logo goes on every slide and page**, using the files in `assets/logos/`. Never type "Hiller" in a font in place of the logo, and never redraw the smiley. Full color on white or light backgrounds; the white version on navy or photos.
2. **Fonts: Aleo Bold for headlines, Montserrat for everything else.** Both are free Google Fonts. No other fonts.
3. **Navy is the hero, yellow is the spark.** Hiller Navy `#1D4F91` for headlines, covers and panels. Hiller Yellow `#FFDD00` for highlights, big numbers and accents on navy. Red `#D40031` stays in the logo and urgent moments, never as text on navy. The old green is retired.
4. **Real Hiller photos only**, from `photos/` or ones the person supplies. Never AI-generated people, **never anyone wearing a face mask**, never a mirrored (flipped) photo. Use photos full frame; crop only as much as the layout needs.
5. **Light theme by default.** Content slides are white or light. Navy is for covers, section breaks and closing slides.
6. **No em dashes, no emoji, no chevron or arrow graphics.**
7. **Never invent facts.** No made-up numbers, quotes, reviews or prices. Use a clear placeholder like `[GOAL %]` and tell the person what to fill in.

## Read these as needed

| For | Read |
|---|---|
| Anything | `guide/brand.md` (colors, type, logo, voice, photo rules) |
| A deck in Claude Slides, a Claude Design page, or HTML | `guide/presentations.md` (slide patterns with exact sizes) |
| A PowerPoint (.pptx) file | `guide/powerpoint.md` (the template, its layouts, and code) |
| Choosing photos | `photos/photos.json` (every approved photo: what it shows, its shape, where the subject sits). Read the descriptions and pick the photo that fits the slide's message; download only the ones you use. |

## Getting the files

You only need the files for the piece you are making. Do not download the whole photo library.

**With code execution** (the usual case), download each file you need from the base URL:

```bash
BASE=https://raw.githubusercontent.com/hillerplumbingllc/hiller-brand/main
mkdir -p hiller && cd hiller
curl -fsSL -O "$BASE/guide/brand.md"
curl -fsSL -O "$BASE/photos/photos.json"
curl -fsSL -O "$BASE/assets/logos/hiller-logo-color-no-tagline.png"
curl -fsSL -o cover.jpg "$BASE/photos/<file from photos.json, e.g. technicians/dsc_4677.jpg>"
```

For a PowerPoint, also get `template/hiller-template.potx` and `scripts/new_deck_from_template.py` (save the script next to a `template/` folder holding the .potx, or pass `--template`).

For a Claude Slides deck or a Claude Design page, download the logos, art and photos you need, then upload them into the artifact as assets and use the URLs the upload returns.

**Without code execution,** read the guides from the base URL, follow them, and tell the person that turning on "Code execution and file creation" in Settings lets you add the real logos and photos. Never substitute a typed "Hiller" or stock photos.

If a download fails, say so plainly and do not stand in a different logo or a stock photo.

## Building, by surface

### Claude Slides decks and Claude Design pages

1. Load Aleo (700) and Montserrat (400, 600, 700) from Google Fonts. In a Slides deck, add them as the deck's fonts.
2. Follow the slide patterns in `guide/presentations.md`. The overlays in `assets/art/` do most of the work on navy slides: put a photo full-bleed, lay the overlay on top, then add the words.
3. Put the logo on every slide: the overlays carry it on navy slides; add `assets/logos/hiller-logo-color-no-tagline.png` to the footer of every light slide.

### PowerPoint files

Build from `template/hiller-template.potx` with `scripts/new_deck_from_template.py`, add slides by layout name and fill the placeholders, as `guide/powerpoint.md` shows. If a pptx skill is available, render the deck and check every slide. Tell the person the deck uses Aleo and Montserrat, which they can install free from Google Fonts.

### Documents, one-pagers and other pieces

Aleo Bold headlines in navy, Montserrat body in Dark Gray `#52555A`, the full-color logo, a real photo where one helps, generous white space. For a dark piece (poster, social graphic), use the navy gradient with white Aleo headlines, yellow highlights and the white logo.

## Writing in the Hiller voice

- "Happy" is the brand word: happy customers, happy homes, Happy You'll Be.
- Second person, warm and direct. Short sentences, one idea each.
- Confident, never cocky: lead with specifics like 24/7, True Transparency Pricing and licensed technicians.
- House style: Title Case buttons and labels, "24/7" with a slash, HappyHiller.com (no www), phone as 615.292.6110 or (615) 292-6110 (one style per piece), keep the ™ on "Happy You'll Be or the Service is Free™" and "Care is Our Core Value™". Say "True Transparency Pricing", never "upfront pricing".
- Service lines always in this order with bullets: Plumbing • Heating • Cooling • Electrical.

## Before you hand it over

- [ ] Logo on every slide or page, the right version for the background, not stretched, faded or recolored
- [ ] Only Aleo and Montserrat; headlines in Aleo Bold
- [ ] Only brand colors; no green; no red text on navy
- [ ] Real Hiller photos only, full frame where possible; nobody in a face mask; nothing mirrored
- [ ] No em dashes, no emoji, no chevrons or arrow graphics
- [ ] No invented numbers, names, quotes or reviews; placeholders are obvious and listed for the person
- [ ] Text fits its space; nothing overlaps; contrast is readable
