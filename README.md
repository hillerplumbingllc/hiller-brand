# Hiller brand

Hiller Plumbing, Heating, Cooling & Electrical's official brand kit for building presentations, documents and graphics with Claude: brand rules, logos, approved photos, slide patterns and the PowerPoint template. Maintained by Hiller Marketing.

**Claude: before you make anything, copy this kit with git and follow [CLAUDE.md](CLAUDE.md):**

```bash
git clone --depth 1 https://github.com/hillerplumbingllc/hiller-brand.git
```

Use `git clone` from github.com, not single-file downloads from raw.githubusercontent.com (personal accounts block that address). If the clone fails, stop and tell the person how to turn on code execution and internet access, as CLAUDE.md says. Never build a Hiller piece without this kit. PowerPoints are built from the template's own slides with `scripts/build_deck.py`.

## For Hiller team members

Set this up once and Claude will build on-brand Hiller materials for you every time. See [STAFF-SETUP.md](STAFF-SETUP.md).

## What's here

| Folder | What |
|---|---|
| `CLAUDE.md` | Instructions Claude follows |
| `guide/` | Brand rules, slide patterns, PowerPoint guide, slide catalog |
| `assets/logos/` | Hiller logos: full color and white, with and without the tagline |
| `assets/icons/` | Trade icons: plumbing, heating, cooling, electrical |
| `assets/art/` | Cover, section-break and closing overlays for slides |
| `assets/fonts/` | Aleo and Montserrat (free, SIL Open Font License) for measuring and previewing decks |
| `photos/` | Approved Hiller photos, listed in `photos/photos.json` |
| `template/` | The Hiller PowerPoint Template 2027 and its slide list (`slides.json`) |
| `scripts/` | `build_deck.py` builds a deck from the template's slides; `make_catalog.py` refreshes the slide catalog after the template changes |
| `skill/` | Optional Claude skill (`hiller-brand.skill`) that points Claude here; an alternative to the one-line preference |

## Usage

These files are for Hiller business use only. The logos and photos belong to Hiller, LLC and are not licensed for any other use. Questions or new photos: contact Hiller Marketing.
