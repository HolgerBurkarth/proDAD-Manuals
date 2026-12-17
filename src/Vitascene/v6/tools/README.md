# Bilder für Kapitel F erzeugen

Die Bilder "Vitascene im Schnittprogramm" sind synthetisch: schematische Nachbauten der Schnittprogramme mit Schrittmarken (1., 2., 3.). So lassen sie sich für jede Sprache ohne neue Screenshots erzeugen.

1. `strings/de.json` nach `strings/<sprache>.json` kopieren und die Werte übersetzen. Menünamen so schreiben, wie das Schnittprogramm sie in dieser Sprache zeigt.
2. `python3 make_host_images.py <sprache>` ausführen. Die PNGs landen in `../<sprache>/m/`.

Voraussetzungen: Python 3, Node.js mit Playwright (Chromium) für `render.js`.
