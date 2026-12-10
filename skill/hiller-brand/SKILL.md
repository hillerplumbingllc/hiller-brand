---
name: hiller-brand
description: "Hiller (Happy Hiller) brand kit. Use whenever making anything for Hiller Plumbing, Heating, Cooling & Electrical, such as decks, PowerPoints, flyers, documents, graphics or pages."
---

# Hiller brand

This skill keeps everything made for Hiller Plumbing, Heating, Cooling & Electrical on brand. The brand rules, logos, approved photos and the PowerPoint template live in Hiller's brand repository on GitHub, so they are always current.

## First step, every time

Copy the kit with git and follow its instructions before you design anything:

```bash
git clone --depth 1 https://github.com/hillerplumbingllc/hiller-brand.git
cat hiller-brand/CLAUDE.md
```

Use `git clone` from github.com. Do not fetch single files from raw.githubusercontent.com: personal Claude accounts block that address by default.

If the clone fails, or you cannot run code, stop. Do not make a stand-in with other colors, typed logos or stock images. Tell the person: "I can't reach the Hiller brand kit from here, so I stopped instead of making something off brand. In Claude, open Settings, then Capabilities, and turn on Code execution and file creation (called Create and edit files on newer Settings pages) and Use the internet while making files (called Allow network egress on some Settings pages). Then send your request again."

PowerPoints are always built from the kit's template with its `scripts/build_deck.py`, never drawn from scratch. CLAUDE.md explains how.

## The rules that matter most

1. The Hiller logo (real file, never typed) on every slide and page.
2. Aleo Bold for headlines, Montserrat for everything else. No other fonts.
3. Navy `#1D4F91` is the hero, Yellow `#FFDD00` the spark. Red `#D40031` only in the logo and urgent moments. No other colors.
4. Real Hiller photos only. Never AI-generated people, never anyone in a face mask, never a mirrored photo.
5. Light theme by default. Navy only for covers, section breaks and closing slides.
6. No em dashes, no emoji, no chevron or arrow graphics.
7. Never invent facts, numbers, quotes, reviews or prices. Use obvious placeholders like `[GOAL %]` and list them for the person.
