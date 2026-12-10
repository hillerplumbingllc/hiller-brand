# Building PowerPoint files from the Hiller template

The official template is `template/hiller-template.potx`. It holds Hiller's Slide Master, theme colors, fonts and 26 layouts with named placeholders, so a deck built from it stays editable and on brand in PowerPoint.

## Start a deck

```bash
python3 scripts/new_deck_from_template.py "/path/to/Deck Name.pptx"
```

This writes an empty .pptx with every Hiller layout and no sample slides. (python-pptx cannot open the .potx directly; this script converts it.) Run it from the repository folder; it finds the template on its own.

## Fill it with python-pptx

```python
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE

PHOTOS = "hiller-brand/photos/"   # after downloading, see CLAUDE.md
prs = Presentation("Deck Name.pptx")
L = {layout.name: layout for layout in prs.slide_layouts}

s = prs.slides.add_slide(L["Cover (Photo)"])
s.placeholders[15].insert_picture(PHOTOS + "[a wide photo from photos.json].jpg")
s.placeholders[0].text = "Q1 Service Review"
s.placeholders[13].text = "Hiller Operations"          # small caps label
s.placeholders[1].text = "Bookings, capacity and reviews"
s.placeholders[14].text = "[Presenter]  ·  [Month Year]"

s = prs.slides.add_slide(L["Title and Text"])
s.placeholders[20].text = "Customer feedback"           # eyebrow label
s.placeholders[0].text = "What customers told us"
tf = s.placeholders[1].text_frame
tf.text = "On-time arrival drives five-star reviews"
tf.add_paragraph().text = "True Transparency Pricing builds trust"

s = prs.slides.add_slide(L["Chart"])
s.placeholders[20].text = "Bookings"
s.placeholders[0].text = "Same-day bookings rose every month"
data = CategoryChartData()
data.categories = ["Jan", "Feb", "Mar"]
data.add_series("Booked", (120, 140, 155))              # real numbers only
chart = s.placeholders[1].insert_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, data).chart
chart.has_title = False                                 # the slide title carries the point
chart.has_legend = False                                # one series needs no legend
s.placeholders[21].text = "Source: [source]"

prs.save("Deck Name.pptx")
```

Rules for PowerPoint output:

- Use layouts and placeholders; do not draw loose text boxes over them. Fill every placeholder you keep, and delete the ones you do not need (`sp = ph._element; sp.getparent().remove(sp)`) so no "Click to add text" prompts remain.
- Photos go into picture placeholders with `insert_picture`, which crops to fill. Pick photos whose subject suits the crop (see `photos/photos.json`).
- The logo, slide numbers, navy panels and accent rules are already on the layouts. Do not add another logo.
- Text is styled by the layouts (Aleo headlines, Montserrat body, brand colors). Avoid setting fonts or colors by hand except for emphasis (bold).
- Charts pick up the theme colors (navy first). Turn off the chart's own title when the slide title says it.
- Keep text short enough to fit; the layouts are sized for about 6 bullets.
- If a pptx skill is available, render the deck to images and look at every slide before handing it over.

## Layouts and placeholder numbers

Slide number placeholders (idx 12) are left out of this table; they fill themselves.

| Layout | Placeholders (idx name) |
|---|---|
| Cover (Photo) | 15 Photo; 0 Title 1; 13 Label; 1 Subtitle 2; 14 Presenter and Date |
| Cover (Photo Mosaic) | 13 Label; 0 Title 1; 1 Subtitle 2; 14 Presenter and Date; 15 Photo Large; 16 Photo Top; 17 Photo Bottom |
| Agenda | 20 Label; 0 Title 1; 1 Agenda List; 15 Photo |
| Section Break (Full Photo) | 15 Photo; 0 Title 1; 13 Section Label |
| Section Break (Photo Band) | 15 Photo; 13 Section Tab; 0 Title 1; 14 Section Description; 16 Section Number |
| Title and Text | 20 Label; 0 Title 1; 1 Body 2 |
| Title and Text (Small Text) | 20 Label; 0 Title 1; 1 Body 2 |
| Two Columns | 20 Label; 0 Title 1; 1 Body 2; 2 Body 3 |
| Comparison | 20 Label; 0 Title 1; 13 Heading 1; 1 Body 2; 14 Heading 2; 2 Body 3 |
| Three Columns | 20 Label; 0 Title 1; 13 Heading 1; 1 Text 1; 14 Heading 2; 2 Text 2; 15 Heading 3; 3 Text 3 |
| Text and Photo | 20 Label; 0 Title 1; 1 Body 2; 15 Photo |
| Table | 20 Label; 0 Title 1; 1 Table 2; 21 Source Note |
| Chart | 20 Label; 0 Title 1; 1 Chart 2; 21 Source Note |
| Chart and Notes | 20 Label; 0 Title 1; 1 Chart 2; 13 Notes Heading; 2 Notes |
| Big Numbers | 20 Label; 0 Title 1; 13 Number 1; 1 Number Label 1; 14 Number 2; 2 Number Label 2; 15 Number 3; 3 Number Label 3; 21 Source Note |
| Timeline | 20 Label; 0 Title 1; 13 Step Number 1; 22 Step Heading 1; 1 Step Text 1; 14 Step Number 2; 23 Step Heading 2; 2 Step Text 2; 15 Step Number 3; 24 Step Heading 3; 3 Step Text 3; 16 Step Number 4; 25 Step Heading 4; 4 Step Text 4 |
| Do and Don’t | 20 Label; 0 Title 1; 15 Photo 1; 1 Text 1; 16 Photo 2; 2 Text 2 |
| Team | 20 Label; 0 Title 1; 15 Photo 1; 26 Name 1; 1 Role 1; 16 Photo 2; 27 Name 2; 2 Role 2; 17 Photo 3; 28 Name 3; 3 Role 3; 18 Photo 4; 29 Name 4; 4 Role 4 |
| Two Photos | 20 Label; 0 Title 1; 15 Photo 1; 1 Caption 1; 16 Photo 2; 2 Caption 2 |
| Photo Grid | 20 Label; 0 Title 1; 15 Photo Large; 16 Photo Top Right; 17 Photo Bottom Right |
| Big Photo | 15 Photo; 13 Caption |
| Quote | 13 Quote; 14 Attribution; 15 Photo |
| Statement | 13 Highlight Label; 0 Statement; 14 Supporting Line |
| Title Only | 20 Label; 0 Title 1 |
| Blank | none |
| Closing | 15 Photo; 0 Title 1; 13 Contact Details |

Notes on a few layouts:

- **Cover (Photo):** use a wide photo with the person in the right third; the navy panel covers the left two thirds.
- **Section Break (Full Photo):** the title shows in large capitals; keep it to one short line. Label example: "Hiller  |  Section 01".
- **Section Break (Photo Band):** Section Tab like "Section 02", Section Number like "02".
- **Big Numbers:** numbers such as "98%" or "12,400"; labels are one short line each.
- **Closing:** Title "Thank you"; Contact Details is the presenter's name, title, email and phone, one per line.

## Patterns that are not PowerPoint layouts yet

The live Hiller template deck in Claude also has patterns that this .potx does not include yet: leader note, mission and values, services overview, icon features, process, stats with photo, donut chart, KPI scorecard, roadmap, SWOT, plans and pricing, testimonials, quote with photo, before and after, and contact. In PowerPoint, build these on the **Title Only** layout following `presentations.md`, using brand colors and fonts; a future version of the template will add them as layouts.
