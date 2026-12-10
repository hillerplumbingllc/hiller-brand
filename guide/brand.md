# Hiller brand reference

Source: Hiller Brand Guidelines, December 2026 (the official brand book). The 2020 brand guide is superseded.

## Who Hiller is

- Hiller Plumbing, Heating, Cooling & Electrical, often called Happy Hiller. Founded in 1990 by Jimmy Hiller in Antioch, Tennessee, with one truck.
- About 600 trucks today, serving Tennessee, Alabama, Kentucky and Florida. 24/7 plumbing, heating, cooling and electrical service, nights, weekends and holidays.
- Core value: **Care is Our Core Value™**. Guarantee: **Happy You'll Be or the Service is Free™**. Sign-off line: **Go Hiller, be happy.**
- Website: HappyHiller.com.

## Color

| Name | Hex | PMS | Use |
|---|---|---|---|
| Hiller Navy | `#1D4F91` | 7686 C | The hero. Headlines on light, covers, panels, primary buttons. |
| Hiller Yellow | `#FFDD00` | 109 C | The spark. Highlights, key words, big numbers and accent lines on navy; icon and number badges. On white it is a shape, never text. |
| Hiller Red | `#D40031` | 199 C | Stays in the logo and urgent moments (emergency call to action). Never red text on navy. |
| Sky Blue | `#009CDE` | 2925 C | Supports in small doses: links, icons, check marks, a second chart series. |
| Dark Gray | `#52555A` | Cool Gray 11 C | Body type. |
| Cool Gray | `#C7C8C6` | Cool Gray 4 C | Lines and dividers. |
| Light Gray | `#F4F4F4` | none | Fields, panels, table banding. |
| White | `#FFFFFF` | none | Space. |

Navy family for depth (gradients and tints):

| Name | Hex | Use |
|---|---|---|
| Navy bright | `#2A66B3` | Light start of navy gradients |
| Navy mid | `#163B69` | Middle of the deep gradient |
| Navy deep | `#0F2747` | Dark end of every navy gradient, photo overlays |
| Navy 10 | `#EAEFF6` | Light slide backgrounds (gradient end), card borders |
| Navy 20 | `#D6E2F0` | Secondary text on navy |
| Yellow light / deep | `#FFEA5C` / `#FFC800` | Ends of the yellow gradient on badges and tiles |

**Retired: the old green (Pantone 339, `#00B387`). Never use it.**

Contrast that passes: white on navy 8.1:1, yellow on navy 6.0:1, Navy 20 on navy 6.2:1, Dark Gray on white 7.5:1, navy on yellow 6.0:1.

### Gradients and shadows

Hiller uses soft gradients and drop shadows for a modern, upscale feel, built only from brand colors:

- Deep navy: `linear-gradient(150deg, #2A66B3 0%, #1D4F91 40%, #0F2747 100%)` for covers, section breaks and closing slides.
- Navy tile: `linear-gradient(145deg, #2A66B3 0%, #1D4F91 45%, #0F2747 100%)`.
- Yellow tile or badge: `linear-gradient(145deg, #FFEA5C 0%, #FFDD00 50%, #FFC800 100%)`.
- Light background: `linear-gradient(160deg, #FFFFFF 0%, #EAEFF6 100%)`.
- Card shadow on light: `0 22px 48px rgba(15,39,71,0.13), 0 3px 8px rgba(15,39,71,0.06)`.
- Photo shadow on light: `0 28px 56px rgba(15,39,71,0.24), 0 4px 12px rgba(15,39,71,0.10)`.
- Anything on navy: `0 28px 60px rgba(4,14,32,0.45), 0 3px 10px rgba(4,14,32,0.25)`.

No purple, pink or rainbow gradients, no glassmorphism, no colored left-border cards.

## Two themes

Nearly everything uses one of two themes. Pick one per piece and commit to it.

- **Light (everyday):** white or Light Gray background, lots of open space, full-color logo, Aleo Bold headlines in Hiller Navy, Montserrat body in Dark Gray, yellow highlights and Sky Blue links in small doses, navy pill buttons with white type.
- **Dark (bold):** Hiller Navy edge to edge, yellow smiley with white logotype, Aleo Bold headlines in white, Hiller Yellow for highlights and key words, yellow pill buttons with navy type. Avoid red type and the red logotype on navy.
- **Decks:** one light deck. Navy only for the cover, section breaks and the closing slide.

## Type

- **Aleo** for headlines, subheads and call-outs: Bold, with Regular or Italic for quotes. The same family as the logotype. Never for long paragraphs. Set large headlines tight (slightly negative letter spacing).
- **Montserrat** for body, labels and data: Regular for text, Bold for labels, emphasis and buttons. Always paired with Aleo.
- **Eyebrows and labels:** Montserrat Bold, all caps, wide letter spacing. Navy on light, yellow or white on navy.
- Both fonts are free from Google Fonts.

## Logo

Files in `assets/logos/`:

- `hiller-logo-color.png`: full color with the "Plumbing • Heating • Cooling • Electrical" tagline. For white or light gray backgrounds, 1.25 inches wide or more.
- `hiller-logo-color-no-tagline.png`: full color without the tagline, for smaller uses such as slide footers.
- `hiller-logo-white.png` and `hiller-logo-white-no-tagline.png`: yellow smiley with white logotype, for navy and dark photos.

Rules:

- The logo goes on every slide and page. Never type "Hiller" in a font in its place.
- Pick the version by background. Never put the full-color logo on navy or on mid-tone colors.
- Never stretch, squish, rotate, tilt, fade or lower the opacity of the logo, and never redraw, recolor or rearrange its parts.
- Clear space: the width of the "r" in Hiller on every side. Minimum sizes: 1.25" in print and marketing, 1" on promo items, 264 × 75 px on screen. Below 1.25" use the version without the tagline.
- The smiley alone can be yellow, white or outlined, never a solid fill in any other color. In one-color printing it is outlined, never filled.
- With Marketing's approval, the logo can be recolored to match a sports team or partner. The shape never changes.

## Service lines

Four trades, always in this order, with bullets between them, never slashes or commas: **Plumbing • Heating • Cooling • Electrical**. An icon always sits with its word. Trade icons are in `assets/icons/` (navy glyph on a yellow disc, PNG and SVG).

## Photography

- Real Hiller photos only: the library in `photos/` (listed in `photos/photos.json`) or photos the user supplies. Never AI-generated people.
- **Never use a photo of anyone wearing a face mask.**
- **Never mirror (flip) a photo.** It reverses the flag, the patches and the logo on the cap. Crop instead.
- Full uniform, every time: Hiller cap, clean white Hiller shirt tucked in, name and logo patches, navy pants. Shoe covers inside the home.
- Trucks park on the street in front of the home, never in the driveway, with cones out.
- Warm, bright, natural light. Put the subject to one side so text can sit on the other.
- If a user supplies a photo that breaks these rules, say so and suggest one from `photos/`.

## Voice

- **Happy is our word.** Reach for "happy" first: happy customers, happy homes, Happy You'll Be. "Smile" backs it up.
- **We talk to you.** Second person, warm and direct.
- **Confident, never cocky.** Lead with guarantees and specifics: 24/7, True Transparency Pricing, licensed technicians.
- **Short and plain-spoken.** One idea per sentence. "Just give Hiller a call."
- **Empathy first.** Name the problem, calm it, then solve it. Safety before sales.

House style:

- Title Case for buttons, labels and service names; sentence case for body copy.
- "24/7" with a slash. HappyHiller.com, no www.
- Phone: 615.292.6110 or (615) 292-6110, one style per piece.
- "True Transparency Pricing", never "upfront pricing".
- Keep the ™ on Happy You'll Be or the Service is Free™ and Care is Our Core Value™.
- No em dashes: use a period, comma or colon. No emoji.
