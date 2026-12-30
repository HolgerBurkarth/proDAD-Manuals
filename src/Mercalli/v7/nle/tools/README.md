# Bilder der Anleitung erzeugen

Alle Bilder sind synthetisch: schematische Nachbauten der Mercalli-Fenster und eines Schnittprogramms, keine Screenshots. So lassen sie sich für jede Sprache neu erzeugen.

1. `strings/de.json` nach `strings/<sprache>.json` kopieren und die Werte übersetzen, mit den Texten der Mercalli-7-Oberfläche.
2. `NODE_PATH=$(npm root -g) python3 make_ui_images.py <sprache>` ausführen. Die PNGs landen in `../<sprache>/m/`. `prodad.png` aus `../de/m/` kopieren.
3. PDF im Hauptordner des Repos erzeugen:
   `python3 tools/md2pdf/md2pdf.py "src/Mercalli/v7/nle/de/Mercalli.md" "Mercalli v7/nle/de/Mercalli.pdf" --title "Mercalli 7 Plug-ins"`

Voraussetzungen: Python 3 mit dem Paket `markdown`, Node.js mit Playwright (Chromium).

Quelle der deutschen Texte: Bilder von Mercalli 7.0 (Build 701) vom 23. und 29.12.2026.
