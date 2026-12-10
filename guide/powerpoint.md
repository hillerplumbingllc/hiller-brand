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
   "text": {"Text 0": "OPERATIONS REVIEW",
            "Text 1": [["", "Q1 Call Center", "Results"]],
            "Text 2": "Wins and next steps",
            "Text 3": "[Presenter Name] · [Month Year]"},
   "pictures": {"Photo": {"file": "photos/technicians/_kr13688.jpg", "focus": [0.7, 0.5]}},
   "notes": "Welcome everyone and set up the three things we will cover."},

  {"use": "agenda",
   "text": {"Text 2": [["Booking rate", "Where we started and where we are"],
                       ["What changed", "Scripts, staffing and follow-up"],
                       ["Next quarter", "Goals and owners"]]}},

  {"use": "title-text",
   "text": {"Text 1": "WHAT CHANGED",
            "Text 2": "Three changes made the difference",
            "Text 3": ["New call script on every line",
                       "Weekend staffing matched to demand",
                       "Same-day callbacks for missed calls"]}},

  {"use": "chart-bar-takeaways",
   "text": {"Text 1": "BOOKING RATE", "Text 2": "Booking rate by month",
            "Text 24": "Key takeaways", "Text 25": ["[Takeaway from your numbers]"]},
   "charts": {"Column chart": {"categories": ["Jan", "Feb", "Mar"],
                               "series": {"Booking rate": [0.61, 0.64, 0.68]},
                               "number_format": "0%"}}},

  {"use": "closing",
   "text": {"Text 2": "[Presenter Name]", "Text 3": ["[Title]", "[Email]", "615.292.6110"]},
   "delete": ["Image 2", "Shape 1"],
   "move": {"Text 2": {"x": 72}, "Text 3": {"x": 72}}}
]}
```

Each slide has `use` (a slide key from the catalog) and any of these. The example above uses made-up placeholders; use the person's own content.

| Field | What it does |
|---|---|
| `text` | Part name to new text. A string is one paragraph. A list is one paragraph per item (bullets, agenda items, lines). When the catalog shows a paragraph as `"a" (style) + "b" (style)`, it has styled parts, such as a bold topic and a smaller description, or a regular and a bold word in a cover title. Pass them as a list inside the list, `[["Topic", "Description"]]`; an empty string leaves that part out, and "+ new line +" in the catalog means the part starts on a new line. A plain string fills only the first part. In a list box, item 1 takes style 1 and later items the style the catalog names; for a sub-point write `{"style": 2, "text": "..."}` where the catalog lists that style. |
| `pictures` | Part name to a photo: a path in `photos/` (or a file the person gave you), or `{"file": ..., "focus": [x, y], "alt": ...}`. The photo is cropped to fill the frame without stretching; `focus` (0 to 1) keeps the subject in view. Pick by the descriptions in `photos/photos.json`. |
| `charts` | Part name to `{"categories": [...], "series": {"Name": [numbers]}, "number_format": "#,##0"}`. The chart stays a real PowerPoint chart that people can edit with Edit Data. Use the person's numbers or clearly labeled illustrative ones. |
| `tables` | Part name to a list of rows (the first row is the header). Rows are added or removed to fit; every row needs the table's number of columns. |
| `move` | Part name to a new position or size in pixels on the 1280 x 720 slide, any of `{"x", "y", "w", "h"}`. Use it to close a gap after deleting something, such as moving the closing slide's name left after removing the headshot. |
| `delete` | Part names to remove, such as an unused card's heading and text, or a template headshot you have no photo for. Delete every part of a card together (the catalog's positions show which parts sit together). |
| `notes` | Speaker notes. The template's own notes are instructions, so the script replaces them; give every slide notes or they end up empty. |

Rules for the plan:

- Keep each text inside the catalog's **fits** (characters per line x lines). Shorter is better; headlines fit on one line. The build warns about any text that will not fit; fix every warning by shortening.
- Fill or delete every part on a slide you use. Every word on a template slide is example text, including badges (MOST POPULAR), units (per month) and labels. The script lists anything still showing the template's example text.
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

Install the brand fonts first, so the preview uses Aleo and Montserrat and not stand-ins, then render the deck and look at each slide:

```bash
mkdir -p ~/.fonts && cp assets/fonts/*.ttf ~/.fonts/ && fc-cache -f
timeout 180 soffice --headless --convert-to pdf "Deck Name.pptx" && pdftoppm -png -r 50 "Deck Name.pdf" slide
```

(If a pptx skill is available, use its render step instead, after installing the fonts: plain `soffice` can hang in some workspaces, and the skill wraps it.) A box whose text is too long shows up shrunk to tiny type or spilling into the next part: shorten it and rebuild. If you cannot render, make sure the build printed no fit warnings.

## 5. Hand it over

Send the .pptx file. In your reply, list every placeholder or illustrative number the person needs to check or fill in. The fonts are embedded in the file, so it looks right in PowerPoint without installing anything.
