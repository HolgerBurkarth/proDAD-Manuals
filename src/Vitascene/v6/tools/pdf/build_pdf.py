import re, markdown, sys, datetime
D='/home/user/proDAD-Manuals/src/Vitascene/v6/de/'
md=open(D+'Vitascene.md',encoding='utf-8').read()
md=md.replace('# ⌨️ ','# ').replace('<div style="page-break-after: always;"></div>','<div class="pb"></div>')
for k,v in {':bulb:':'💡',':exclamation:':'❗',':warning:':'⚠️'}.items(): md=md.replace(k,v)
body=markdown.markdown(md,extensions=['tables','sane_lists'])
css='''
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
p:has(> img:only-child){text-align:left}
code{background:#f6f8fa;padding:1px 4px;border-radius:4px}
ul,ol{padding-left:2em}
.pb{display:none}.pb+*{break-before:page}
'''
html=f'<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><base href="file://{D}"><style>{css}</style></head><body>{body}</body></html>'
open('/tmp/vita.html','w',encoding='utf-8').write(html)
