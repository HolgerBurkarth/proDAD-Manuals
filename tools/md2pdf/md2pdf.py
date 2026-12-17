#!/usr/bin/env python3
"""Markdown-Anleitung -> PDF (A4), fuer alle Anleitungen im Repo.

Aufruf:
    python3 tools/md2pdf/md2pdf.py <anleitung.md> <ausgabe.pdf> [--title "Kopfzeile"] [--date JJJJ-MM-TT]

Benoetigt: Python-Paket "markdown", Node.js mit Playwright (Chromium).
Bilder werden relativ zur .md-Datei geladen. Bilder, die mit Faktor 1.5 gerendert
wurden (synthetische Bilder), erscheinen in normaler Groesse; Dateien mit "prodad"
im Namen (Logo) mit Faktor 2.
"""
import argparse, datetime, os, subprocess, sys, tempfile
from pathlib import Path
import markdown

CSS = '''
body{font-family:"Segoe UI","Noto Sans",Arial,sans-serif;font-size:14px;line-height:1.6;color:#1f2328;padding:0 8px}
h1,h2,h3{font-weight:600;line-height:1.25;margin-top:24px;margin-bottom:12px}
h1{font-size:2em;padding-bottom:.3em;border-bottom:1px solid #d0d7de}
h2{font-size:1.5em;padding-bottom:.3em;border-bottom:1px solid #d0d7de}
h3{font-size:1.2em}
a{color:#0969da;text-decoration:none}
table{border-collapse:collapse;margin:12px 0;page-break-inside:avoid}
th,td{border:1px solid #d0d7de;padding:5px 10px;vertical-align:top}
th{background:#f6f8fa}
blockquote{margin:12px 0;padding:4px 14px;border-left:4px solid #d0d7de;color:#444;background:#f6f8fa}
img{max-width:100%;page-break-inside:avoid}
code{background:#f6f8fa;padding:1px 4px;border-radius:4px}
ul,ol{padding-left:2em}
.pb{display:none}.pb+*{break-before:page}
'''
EMOJI = {':bulb:': '💡', ':exclamation:': '❗', ':warning:': '⚠️', '⌨️ ': ''}
PAGE_BREAK = '<div style="page-break-after: always;"></div>'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('md'); ap.add_argument('pdf')
    ap.add_argument('--title', default=None)
    ap.add_argument('--date', default=datetime.date.today().isoformat())
    a = ap.parse_args()
    src = Path(a.md).resolve()
    text = src.read_text(encoding='utf-8')
    for k, v in EMOJI.items():
        text = text.replace(k, v)
    text = text.replace(PAGE_BREAK, '<div class="pb"></div>')
    body = markdown.markdown(text, extensions=['tables', 'sane_lists'])
    html = (f'<!DOCTYPE html><html><head><meta charset="utf-8">'
            f'<base href="{src.parent.as_uri()}/"><style>{CSS}</style></head><body>{body}</body></html>')
    with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf-8') as f:
        f.write(html); tmp = f.name
    title = a.title or src.stem
    js = Path(__file__).with_name('render.js')
    try:
        subprocess.run(['node', str(js), tmp, str(Path(a.pdf).resolve()), title, a.date], check=True)
    finally:
        os.unlink(tmp)


if __name__ == '__main__':
    main()
