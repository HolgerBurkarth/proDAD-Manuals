# md2pdf

Erzeugt aus einer Markdown-Anleitung (`src/<Produkt>/<Version>/<sprache>/*.md`) ein A4-PDF im Stil der übrigen PDFs im Repo (Chromium, Kopfzeile mit Titel und Datum, Seitenzahlen unten).

```
pip install markdown
npm install -g playwright   # falls noch nicht vorhanden
NODE_PATH=$(npm root -g) python3 tools/md2pdf/md2pdf.py "src/Vitascene/v6/de/Vitascene.md" "Vitascene v2-v6/de/vitascene-help.pdf" --title "Vitascene 6"
```

- `<div style="page-break-after: always;"></div>` erzeugt einen Seitenumbruch.
- `:bulb:`, `:exclamation:`, `:warning:` werden zu Emojis.
- Bilder werden relativ zur .md-Datei geladen und mit Faktor 1,5 verkleinert (die synthetischen Bilder sind mit Faktor 1,5 gerendert). Dateien mit „prodad“ im Namen (Logo) mit Faktor 2.
