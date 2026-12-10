# Hiller brand: instructions for Claude

You are building something for **Hiller Plumbing, Heating, Cooling & Electrical** (Happy Hiller). This repository is Hiller's official, approved source for brand rules, logos, photos and the PowerPoint template, maintained by Hiller Marketing. Follow it for the look of everything you make; follow the person you are helping for the content. If the two conflict, do what they ask and tell them which brand rule it breaks.

## Step 1: get the kit (always, before anything else)

Copy the whole kit into your workspace with git:

```bash
git clone --depth 1 https://github.com/hillerplumbingllc/hiller-brand.git
cd hiller-brand
```

Use `git clone` from `github.com`. Do not download single files from `raw.githubusercontent.com`: personal Claude accounts block that address by default, while `github.com` is allowed. Every path below is relative to the `hiller-brand` folder you just cloned.

**If the clone fails, or you cannot run code at all, stop.** Do not build a stand-in with other colors, typed logos or stock images: an off-brand deck is worse than none. Reply with exactly this, then wait:

> I can't reach the Hiller brand kit from here, so I stopped instead of making something off brand. In Claude, open Settings, then Capabilities, and turn on **Code execution and file creation** (called **Create and edit files** on newer Settings pages) and **Use the internet while making files** (called **Allow network egress** on some Settings pages; the standard download sites setting is enough). Then send your request again.

## Step 2: read what the piece needs

| Making | Read |
|---|---|
| Anything | `guide/brand.md` (colors, type, logo, voice, photo rules) |
| A presentation or PowerPoint (the default for "a Hiller presentation" or "a Hiller deck") | `guide/powerpoint.md`, then `guide/slide-catalog.md` |
| A Claude Slides deck, Claude Design page or HTML page (only when the person asks for one) | `guide/presentations.md` |
| Picking photos | `photos/photos.json`: every approved photo, what it shows, its shape and where the subject sits |

## Step 3: build

**PowerPoint (the usual case).** Never draw a deck from scratch and never start from a blank or default PowerPoint. Build every deck from `template/Hiller-PowerPoint-Template-2027.pptx` with `scripts/build_deck.py`, which copies the template's own slides (logo, colors, fonts, locked brand art, real charts) and fills in your words, photos and numbers. `guide/powerpoint.md` shows how. Then render it and look at every slide before you hand it over. If a general PowerPoint skill is available, use it only to render and check the file: never its from-scratch building, palettes or fonts.

**Claude Slides decks and Claude Design pages.** Follow `guide/presentations.md`. Upload the logos, art and photos you use from this folder as assets.

**Documents, one-pagers and other pieces.** Aleo Bold headlines in navy, Montserrat body in Dark Gray `#52555A`, the full-color logo from `assets/logos/`, a real photo where one helps, generous white space. For a dark piece (poster, social graphic), use the navy gradient with white Aleo headlines, yellow highlights and the white logo.

## The rules that matter most

1. **The Hiller logo goes on every slide and page.** In a template deck it is already there and locked. Elsewhere use the files in `assets/logos/`. Never type "Hiller" in a font in place of the logo, and never redraw the smiley.
2. **Fonts: Aleo Bold for headlines, Montserrat for everything else.** No other fonts.
3. **Navy is the hero, yellow is the spark.** Hiller Navy `#1D4F91` for headlines, covers and panels. Hiller Yellow `#FFDD00` for highlights and accents on navy. Red `#D40031` stays in the logo and urgent moments, never as text on navy. The old green is retired. No other colors.
4. **Real Hiller photos only**, from `photos/` or ones the person supplies. Never AI-generated people, **never anyone wearing a face mask**, never a mirrored photo. Never put a real person's photo next to someone else's name. Skip photos whose description says they show the older van wrap (844-MYHILLER).
5. **Light theme by default.** Navy is for covers, section breaks and closing slides.
6. **No em dashes, no emoji, no chevron or arrow graphics.**
7. **Never invent facts.** No made-up numbers, results, quotes, reviews, prices, warranties or product claims. Use only what the person gave you. Label example math as illustrative, and use a clear placeholder like `[GOAL %]` for anything you don't know. List every placeholder for the person.

## Writing in the Hiller voice

- "Happy" is the brand word: happy customers, happy homes, Happy You'll Be.
- Second person, warm and direct. Short sentences, one idea each.
- Confident, never cocky: lead with specifics like 24/7, True Transparency Pricing and licensed technicians.
- House style: Title Case buttons and labels, "24/7" with a slash, HappyHiller.com (no www), phone as 615.292.6110 or (615) 292-6110 (one style per piece), keep the ™ on "Happy You'll Be or the Service is Free™" and "Care is Our Core Value™". Say "True Transparency Pricing", never "upfront pricing".
- Service lines always in this order with bullets: Plumbing • Heating • Cooling • Electrical.

## Before you hand it over

- [ ] Built from the template (PowerPoint) or with the files in this folder: logo on every slide or page, the right version for the background
- [ ] Only Aleo and Montserrat; only brand colors; no green; no red text on navy
- [ ] Real Hiller photos only; nobody in a face mask; nothing mirrored; no template person left beside another person's name
- [ ] No em dashes, no emoji, no chevrons or arrow graphics
- [ ] No invented numbers, names, quotes or claims; placeholders are obvious and listed for the person
- [ ] No leftover template text ("goes here", "Short label", "Team member"); `build_deck.py` lists any it finds
- [ ] You rendered every slide and looked at it: text fits its box, nothing overlaps
