# Fonts

Aleo (headlines) and Montserrat (everything else), regular, bold, italic and bold italic. Both are free under the SIL Open Font License 1.1 (see the OFL files here) and also available from Google Fonts.

The PowerPoint template embeds both fonts, so decks look right without installing anything. Claude uses these files to measure text and to render decks for checking:

```bash
mkdir -p ~/.fonts && cp assets/fonts/*.ttf ~/.fonts/ && fc-cache -f
```
