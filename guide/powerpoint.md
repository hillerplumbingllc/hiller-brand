# Building a Hiller PowerPoint

Every Hiller deck is built from the official template, `template/Hiller-PowerPoint-Template-2027.pptx`, by copying its slides and filling them in. Do not draw slides from scratch, do not start from a blank or default PowerPoint, and do not restyle anything: the template already carries the logo, colors, fonts, locked brand art and real, editable charts.

`scripts/build_deck.py` does the copying. You write a short JSON plan of which template slides to use and what goes in them; the script builds the .pptx.

## 1. Plan the deck

- One message per slide. Match the number of slides the person asked for.
- Start with a cover (`cover`, or one of the alternate covers), end with `closing` or `contact` if it fits the talk.
- Pick each slide from `guide/slide-catalog.md`. Vary the layouts: text, columns, photos, numbers, charts. A layout can be used more than once.
- Use only the person's facts. Example math they asked for (such as "a 25% lift on an illustrative $400 ticket") is fine when it is labeled illustrative. Anything else you don't know becomes a placeholder like `[GOAL %]`.

## 2. Write the plan (spec.json)

```json
{"slides": [
  {"use": "cover",
   "text": {"Text 0": "DISTRICT MEETING",
            "Text 1": "Three Options on Every Call",
            "Text 2": "Elevating the standard across every trade",
            "Text 3": "District Manager · [Month Year]"},
   "pictures": {"Photo": {"file": "photos/technicians/dsc_4677.jpg", "focus": [0.7, 0.5]}},
   "notes": "Open with why this matters to customers."},

  {"use": "title-text",
   "text": {"Text 1": "THE STANDARD",
            "Text 2": "Three options, every call",
            "Text 3": ["Present at least three meaningful options",
                       "Explain the benefits of each one",
                       "Let the customer choose what fits"]}},

  {"use": "chart-bar-takeaways",
   "text": {"Text 1": "THE IMPACT", "Text 2": "What a 25% lift looks like",
            "Text 24": "Illustrative example",
            "Text 25": ["Starting ticket: $400", "With three options: $500"]},
   "charts": {"Column chart": {"categories": ["One option", "Three options"],
                               "series": {"Average ticket": [400, 500]},
                               "number_format": "$#,##0"}}},

  {"use": "agenda",
   "text": {"Text 2": [["Why it matters", "Customers choose, we educate"],
                       ["The standard", "Three options on every call"]]}}
]}
```

Each slide has `use` (a slide key from the catalog) and any of:

| Field | What it does |
|---|---|
| `text` | Part name to new text. A string is one paragraph. A list is one paragraph per item (bullets, agenda items, lines). When the catalog shows a paragraph as `"a" + "b"`, it has two styled parts (a bold topic and a smaller description, for example): pass them as a list inside the list, `[["Topic", "Description"]]`. In a list box, item 1 takes style 1 and later items the style the catalog names; for a sub-point write `{"style": 2, "text": "..."}` where the catalog lists that style. |
| `pictures` | Part name to a photo: a path in `photos/` (or a file the person gave you), or `{"file": ..., "focus": [x, y], "alt": ...}`. The photo is cropped to fill the frame without stretching; `focus` (0 to 1) keeps the subject in view. Pick by the descriptions in `photos/photos.json`. |
| `charts` | Part name to `{"categories": [...], "series": {"Name": [numbers]}, "number_format": "#,##0"}`. The chart stays a real PowerPoint chart that people can edit with Edit Data. Use the person's numbers or clearly labeled illustrative ones. |
| `tables` | Part name to a list of rows (the first row is the header). Rows are added or removed to fit; every row needs the table's number of columns. |
| `delete` | Part names to remove, such as an unused card's heading and text, or a template headshot you have no photo for. Delete every part of a card together (the catalog's positions show which parts sit together). |
| `notes` | Speaker notes. The template's own notes are instructions, so the script replaces them; give every slide notes or they end up empty. |

Rules for the plan:

- Keep each text within the catalog's `max` characters. Shorter is better; headlines fit on one line.
- Fill or delete every text part on a slide you use. The script lists anything still showing the template's example text.
- Locked parts (logo, overlays, backgrounds) are not in the catalog and cannot be changed. Do not add another logo.
- Photos of named people (team, leader, closing headshot): use them only with the person's own name, or delete them. Never leave a template headshot beside someone else's name.
- No em dashes anywhere: the script refuses them.

## 3. Build

```bash
pip install python-pptx 2>/dev/null   # only if it is missing
python3 scripts/build_deck.py spec.json "Deck Name.pptx"
```

Run it from the `hiller-brand` folder. If it stops, its message names the slide and part to fix.

## 4. Look at every slide

Render the deck and look at each slide:

```bash
soffice --headless --convert-to pdf "Deck Name.pptx" && pdftoppm -png -r 50 "Deck Name.pdf" slide
```

(If a pptx skill is available, use its render step instead.) Fix text that overflows its box or runs into another part by shortening it, then rebuild. If you cannot render, keep every text well under its `max`.

## 5. Hand it over

Send the .pptx file. In your reply, list every placeholder or illustrative number the person needs to check or fill in. The fonts are embedded in the file, so it looks right in PowerPoint without installing anything.
