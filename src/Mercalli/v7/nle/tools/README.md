# Bilder der Anleitung erzeugen

Alle Bilder sind synthetisch: schematische Nachbauten der Mercalli-Fenster und eines Schnittprogramms, keine Screenshots. So lassen sie sich für jede Sprache neu erzeugen.

1. `strings/de.json` nach `strings/<sprache>.json` kopieren und die Werte übersetzen, mit den Texten der Mercalli-7-Oberfläche.
2. `NODE_PATH=$(npm root -g) python3 make_ui_images.py <sprache>` ausführen. Die PNGs landen in `../<sprache>/m/`. `prodad.png` aus `../de/m/` kopieren.
3. PDF im Hauptordner des Repos erzeugen:
   `python3 tools/md2pdf/md2pdf.py "src/Mercalli/v7/nle/de/Mercalli.md" "Mercalli v7/nle/de/Mercalli.pdf" --title "Mercalli 7 Plug-ins"`

Logo und Schriftzüge liegen in `assets/`: `prodad.svg` ist das originale proDAD-Logo, `wordmarks.json` enthält die Produktnamen als Umrisse in der Schrift Anna. Die Schriftdatei selbst gehört nicht ins Repo. Für einen neuen Namen die Liste `NAMES` in `make_wordmarks.py` ergänzen und `python3 make_wordmarks.py <Pfad zu Anna.ttf>` ausführen (braucht das Paket `fonttools`).

Voraussetzungen: Python 3 mit dem Paket `markdown`, Node.js mit Playwright (Chromium).

Quelle der deutschen Texte: Bilder von Mercalli 7.0 (Build 701) vom 23. und 29.12.2026.
