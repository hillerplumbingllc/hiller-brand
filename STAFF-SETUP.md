# Get on-brand Hiller materials from Claude

One-time setup, about one minute. No connectors, no downloads.

## Set it up once

1. In Claude, open **Settings** and find your **personal preferences** (the box where you tell Claude what to keep in mind in every chat).
2. Paste this line into it:

   > When I make anything for Hiller (decks, PowerPoints, flyers, documents, graphics), first read and follow https://github.com/hillerplumbingllc/hiller-brand/blob/main/CLAUDE.md and use its logos, photos and templates.

3. Save. That's it.

## Use it

Ask Claude the way you normally would:

- "Make me a deck on our Q1 call center results."
- "Build a one-page flyer for the Happy Hiller Club."
- "Turn these notes into a PowerPoint for my branch meeting."

Claude will use Hiller's fonts, colors, logo and real Hiller photos automatically.

## If something looks off

- **No logo or photos?** Make sure **Code execution and file creation** is turned on in Settings > Capabilities. Claude needs it to add the real files.
- **Fonts look wrong in PowerPoint?** Install Aleo and Montserrat, both free from Google Fonts.
- **Not using the brand at all?** Add "use the Hiller brand guide" to your request, or paste the link above.

## Prefer a skill?

Instead of the preference line, you can add the Hiller skill: download [`skill/hiller-brand.skill`](skill/hiller-brand.skill), then in Claude go to **Settings > Capabilities > Skills** and upload it. It does the same thing: points Claude to this kit whenever you make something for Hiller. Use one or the other, not both.
