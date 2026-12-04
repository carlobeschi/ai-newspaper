#!/usr/bin/env python3
"""Scrive una pagina statica per ogni numero del Settimanale (it e en): settimanale/numero/<data>/index.html.

La pagina ha titolo, descrizione e immagine del numero, così i link condivisi mostrano la sua copertina
e i motori di ricerca ne leggono il contenuto; chi la apre viene portato al numero nella pagina principale.
Uso: python3 scripts/pagine.py   (dalla radice del repository; lo lancia anche feeds.yml)
"""
import json
from html import escape
from pathlib import Path
from urllib.parse import urljoin

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://carlobeschi.github.io/ai-newspaper/"
LANG = {
    "it": {"dir": "settimanale/", "name": "Il Settimanale dell'AI", "site": "I giornali dell'AI", "locale": "it_IT",
           "issue": "Numero {n} · settimana {range}", "toc": "In questo numero", "read": "Leggi il numero"},
    "en": {"dir": "en/settimanale/", "name": "AI Weekly", "site": "The AI papers", "locale": "en_GB",
           "issue": "Issue {n} · week of {range}", "toc": "In this issue", "read": "Read the issue"},
}


def image(x, base):
    c = x["cover"]
    f = (c.get("art") or {}).get("small") or (c.get("art") or {}).get("file") or (c.get("photo") or {}).get("file")
    return urljoin(base, f) if f else SITE + "settimanale/img/og.png"


def page(lang, x):
    L, d = LANG[lang], x["date"]
    base = SITE + L["dir"]
    url = f"{base}numero/{d}/"
    c, e = x["cover"], lambda s: escape(str(s), quote=True)
    title = f"{c['title']} — {L['name']}"
    chapters = [a["title"] for a in x["features"]] + [x["opinion"]["title"]]
    alt = {k: f"{SITE}{v['dir']}numero/{d}/" for k, v in LANG.items()}
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(c['standfirst'])}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="it" href="{alt['it']}">
<link rel="alternate" hreflang="en" href="{alt['en']}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="{e(L['site'])}">
<meta property="og:title" content="{e(c['title'])}">
<meta property="og:description" content="{e(c['standfirst'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{e(image(x, base))}">
<meta property="og:locale" content="{L['locale']}">
<meta property="article:published_time" content="{d}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="32x32" href="{SITE}assets/icone/s-32.png">
<script>location.replace('../../'+(location.hash.length>1?location.hash:'#n-{d}'))</script>
</head>
<body>
<main>
<p>{e(L['name'])} · {e(L['issue'].format(n=x['n'], range=x['range']))}</p>
<h1>{e(c['title'])}</h1>
<p>{e(c['standfirst'])}</p>
<h2>{e(L['toc'])}</h2>
<ol>{''.join(f'<li>{e(t)}</li>' for t in chapters)}</ol>
<p><a href="../../#n-{d}">{e(L['read'])}</a></p>
</main>
</body>
</html>
"""


def main():
    for lang, L in LANG.items():
        issues = json.loads((ROOT / L["dir"] / "data/issues.json").read_text())["issues"]
        for x in issues:
            out = ROOT / L["dir"] / "numero" / x["date"] / "index.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(page(lang, x))
        print(f"{L['dir']}numero/: {len(issues)} pagine")


if __name__ == "__main__":
    main()
