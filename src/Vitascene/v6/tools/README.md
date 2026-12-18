# Bilder der Anleitung erzeugen

Alle Bilder der Anleitung sind synthetisch: schematische Nachbauten von Vitascene und den Schnittprogrammen mit Schrittmarken (1., 2., 3.) und Kennbuchstaben (A–G). So lassen sie sich für jede Sprache ohne neue Screenshots erzeugen.

1. `strings/de.json` nach `strings/<sprache>.json` kopieren und die Werte übersetzen. Menünamen der Schnittprogramme so schreiben, wie das Programm sie in dieser Sprache zeigt; Texte im Abschnitt `ui` wie in der Vitascene-Oberfläche.
2. `python3 make_ui_images.py <sprache>` (Vitascene-Fenster) und `python3 make_host_images.py <sprache>` (allgemeines Schnittprogramm; mit `--hosts` zusätzlich je Programm) ausführen. Die PNGs landen in `../<sprache>/m/`.

Voraussetzungen: Python 3, Node.js mit Playwright (Chromium) für `render.js` (bei globaler Installation `NODE_PATH=$(npm root -g)` setzen).

Texte im Abschnitt `ui` stammen aus der Vitascene-Oberfläche: Setup 6.0.609.2, `al/<sprache>-default/main.genlag` und `al/epmain-resource.dat` (Polnisch aus dem Projektstand vom 17.12.2026). Türkisch aus dem Projektstand vom 18.12.2026 (`turkish-default/main.genlag`), nur „Filter Presets“ bleibt Englisch, weil `epmain-resource.dat` kein Türkisch hat; Vereinfachtes Chinesisch ist aus Traditionell umgesetzt, wo `epmain-resource.dat` keinen Text hat.
