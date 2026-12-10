# Hiller slide patterns (Claude Slides, Claude Design, HTML)

These patterns come from the official Hiller PowerPoint template (December 2026). Sizes are for a 1920 × 1080 slide; scale them proportionally for other sizes.

## Contents

1. Deck basics
2. Shared pieces (eyebrow, title, footer, accent rule, cards, badges)
3. Slide patterns: cover, agenda, section breaks, text, columns, text and photo, big numbers, KPI scorecard, charts, tables, timeline, quote, statement, team, closing
4. Using the art overlays

## 1. Deck basics

- **One light deck.** Content slides use the light background `linear-gradient(160deg, #FFFFFF 0%, #EAEFF6 100%)`. Navy is only for the cover, section breaks and the closing slide.
- **Margins:** content starts at x = 86 to 108 px and stays within about 1748 px of width.
- **Fonts:** Aleo Bold (headlines), Montserrat (everything else). Body text never below 24 px.
- **The logo on every slide.** Light slides: `hiller-logo-color-no-tagline.png` at the bottom left (left 86, top 1000, 154 × 40). Navy slides: the white logo (the art overlays already include it).
- **One message per slide.** The headline states the point ("Same-day bookings rose 12%"), not the topic ("Bookings").
- Speaker detail goes in the notes, not on the slide.

## 2. Shared pieces

| Piece | Spec |
|---|---|
| Eyebrow (small label above a title) | Montserrat Bold 24 px, caps, letter-spacing 6 px, Hiller Navy, at top 52 |
| Title | Aleo Bold 64 px, line-height 1.05, letter-spacing -1 px, Hiller Navy, at top 100 |
| Body bullets | Montserrat 36 to 40 px (30 px for dense slides), Dark Gray `#52555A`, 3 to 5 bullets, key phrase in bold navy |
| Footer | color logo bottom left; slide number bottom right in Montserrat 20 px |
| Accent rule | a 64 × 4 px yellow bar with rounded ends and an 8 px yellow dot beside it, under a headline on navy or a photo (scale up on covers) |
| Card | white, radius 36 px, shadow `0 16px 48px rgba(15,39,71,0.14)`; card heading Aleo Bold 44 px navy; card text Montserrat 32 px |
| Icon badge | 112 px circle, yellow gradient, navy icon inside; or a navy circle with a yellow icon |
| Number badge | yellow gradient circle with an Aleo Bold navy number |
| Photo frame | object-fit cover, radius 36 px, shadow `0 22px 56px rgba(15,39,71,0.24)` |
| Pill tag | navy gradient pill with white Montserrat Bold, or yellow pill with navy text |

## 3. Slide patterns

**Cover (Photo)**
A wide photo full-bleed (1920 × 1080) with the person in the right third. On top, `assets/art/cover-panel.png` at left 0, top 0, 1490 × 1080: it is the navy panel with the white logo and accent dash already on it. Over that: a small white caps label (Montserrat Bold 28 px, letter-spacing 6 px) at about top 295; the title in Aleo 112 px white, line-height 0.9, at left 108, top 374, width about 790 (Regular for the first word or line, **Bold** for the key words); the subtitle in Montserrat 44 px `#D6E2F0` at top 742; presenter and date in Montserrat Bold 24 px white at top 943.

**Agenda**
Light slide. Title "Agenda". A numbered list in Montserrat 44 px with navy numbers, each item with an optional one-line description in 28 px. Optionally a rounded photo on the right third.

**Section break: Full Photo** (the main option)
Photo full-bleed. On top, `assets/art/section-photo-tint.png` at 1920 × 1080 (navy tint, yellow line and dot, small white logo). The section title in **Montserrat Bold 168 px, all caps**, white, line-height 0.85, at left 108, top about 750, one line. Under it a white label "Hiller | Section 01" in Montserrat Bold 24 px, letter-spacing 5 px.

**Section break: Photo Band** (the alternate)
Photo across the top (1920 × 677). A navy band below it (`linear-gradient(90deg, #1D4F91, #0F2747)`). A yellow tab (pill, 281 × 81) straddling the photo edge at left 108 with "SECTION 02" in navy Montserrat Bold caps. Title in Aleo Bold 100 px white; description in Montserrat 40 px `#C9D6E8`; a giant section number in Aleo Bold 300 px `#2F65AD` on the right; white logo bottom right.

**Title and Text**
Light slide, eyebrow, title, bullets starting at top 274. Up to 6 bullets with optional sub-bullets.

**Two Columns / Comparison / Three Columns**
White cards side by side, each with an icon badge or a number badge at the top, an Aleo heading and short Montserrat text. For comparisons, label each side with a navy or yellow pill.

**Text and Photo**
Bullets on the left half; a rounded photo with a shadow on the right (about 760 × 820).

**Big Numbers**
Three white cards, each with a navy icon badge, a big number in Aleo Bold 132 px navy, and a label in Montserrat 32 px. Or a navy panel on the left with three stacked yellow numbers and white labels, beside a real photo on the right.

**KPI scorecard**
Cards in a row. Each: a 48 px yellow icon disc with a navy icon before a small caps label, a large navy value with a "% of goal" line, and a thin progress bar (navy fill on a `#EAEFF6` track).

**Charts**
Series colors in order: Hiller Navy `#1D4F91`, Sky Blue `#009CDE`, Hiller Yellow `#FFDD00`, Dark Gray `#52555A`, Cool Gray `#C7C8C6`. Montserrat labels at 24 px or more, light gridlines `#DEDFE0`, no 3D. Put the takeaway in the title. Donut charts: navy and yellow segments with the key figure in the middle in Aleo Bold.

**Tables**
Header row navy with white Montserrat Bold; rows alternate white and `#F4F6F9`; 2 px Cool Gray row lines; first column bold navy; numbers right-aligned; a total row in bold navy with a 4 px navy rule above it.

**Timeline and roadmap**
A navy line with yellow numbered dots for steps or milestones. Quarters or phases as plain text labels with month ranges under a thin navy rule, not as pills. Up to 7 rows for a roadmap.

**Quote**
A giant yellow quotation mark (Aleo Bold, about 400 px), the quote in Aleo Bold 64 px navy, attribution in Montserrat Bold caps. Optional rounded photo of the speaker. Never invent a quote.

**Statement**
One big sentence in Aleo Bold 88 px navy, with a yellow highlight bar (Aleo Bold 40 px navy on `#FFDD00`, radius 20) on the key phrase or above it.

**Team**
Up to four round headshots (white ring, drop shadow), names in Montserrat Bold, roles in Montserrat Regular.

**Closing**
Photo full-bleed; `assets/art/closing-panel.png` on top at left 0, 1490 × 1080 (navy panel with the white logo at the bottom). "Thank you" in Aleo Bold 128 px white at left 108, top about 330. Below, a row: the presenter's headshot in a 176 px white circle with a drop shadow, then the name in Montserrat Bold 40 px white, title, email and phone in 30 px `#D6E2F0`. Use the real presenter's details or clear placeholders.

## 4. Using the art overlays

`assets/art/` holds three transparent PNGs that carry the brand's angled navy panel, accent rule and logo, so you do not have to rebuild them:

| File | Use | Place at |
|---|---|---|
| `cover-panel.png` | Cover | left 0, top 0, 1490 × 1080, over a full-bleed photo |
| `section-photo-tint.png` | Section break (Full Photo) | 0, 0, 1920 × 1080, over a full-bleed photo |
| `closing-panel.png` | Closing slide | left 0, top 0, 1490 × 1080, over a full-bleed photo |

Choose photos whose subject sits in the right third so the panel does not cover a face (see `photos/photos.json`: `subject` tells you where the person sits).
