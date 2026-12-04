#!/usr/bin/env python3
"""Scrive una pagina statica per ogni numero del Settimanale (it e en): settimanale/numero/<data>/index.html.

Ogni pagina è la pagina del Settimanale (settimanale/index.html o la versione inglese) con:
- <base href="../../">, così immagini, dati e link relativi funzionano come nella pagina principale;
- data-issue="<data>" su <html>: la pagina mostra quel numero (non l'ultimo);
- titolo, descrizione, immagine e URL del numero nei meta tag (anteprime dei link condivisi);
- il testo completo del numero in HTML semplice dentro <main id="app">, per chi legge la pagina senza JavaScript
  (motori di ricerca, anteprime); con JavaScript la pagina lo sostituisce con l'impaginazione normale.
Uso: python3 scripts/pagine.py   (dalla radice del repository, dopo ogni modifica ai numeri o alla pagina)
"""
import json
import re
import shutil
from html import escape
from pathlib import Path
from urllib.parse import urljoin

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://carlobeschi.github.io/ai-newspaper/"
LANG = {
    "it": {"dir": "settimanale/", "name": "Il Settimanale dell'AI", "issue": "Numero {n} · settimana {range}",
           "brief": "La settimana in breve", "society": "Società", "watch": "Da tenere d'occhio", "src": "Per approfondire"},
    "en": {"dir": "en/settimanale/", "name": "AI Weekly", "issue": "Issue {n} · week of {range}",
           "brief": "The week in brief", "society": "Society", "watch": "Watch list", "src": "Further reading"},
}


def e(s):
    return escape(str(s), quote=True)


def link(url, text):
    return f'<a href="{e(url)}">{e(text)}</a>' if re.match(r"https?://", url or "") else e(text)


def paras(body):
    return "".join(f"<h3>{e(p[3:])}</h3>" if p.startswith("## ") else f"<p>{e(p)}</p>" for p in body if p)


def article(a, L, level="h2"):
    out = [f"<article id=\"s-{e(a['id'])}\"><p>{e(a.get('section', ''))} · {e(a.get('tag', ''))}</p>",
           f"<{level}>{e(a['title'])}</{level}>"]
    if a.get("standfirst"):
        out.append(f"<p><strong>{e(a['standfirst'])}</strong></p>")
    out.append(paras(a.get("body", [])))
    if a.get("sources"):
        out.append(f"<h4>{e(L['src'])}</h4><ul>" +
                   "".join(f"<li>{link(s.get('url'), s.get('label', ''))}</li>" for s in a["sources"]) + "</ul>")
    return "".join(out) + "</article>"


def static_body(x, L):
    out = [f"<div class=\"static\"><header><p>{e(L['name'])} · {e(L['issue'].format(n=x['n'], range=x['range']))}</p></header>",
           article(x["cover"], L, "h1")]
    out += [article(a, L) for a in x["features"]]
    out.append(article(x["opinion"], L))
    if x["society"]:
        out.append(f"<section><h2>{e(L['society'])}</h2>" + "".join(article(s, L, "h3") for s in x["society"]) + "</section>")
    if x["brief"]:
        out.append(f"<section><h2>{e(L['brief'])}</h2><ul>" + "".join(
            f"<li><strong>{e(b.get('day', ''))} · {link(b.get('url'), b['title'])}</strong> {e(b.get('text', ''))}</li>"
            for b in x["brief"]) + "</ul></section>")
    if x["watch"]:
        out.append(f"<section><h2>{e(L['watch'])}</h2><ul>" + "".join(
            f"<li><strong>{e(w.get('when', ''))}</strong> {e(w.get('text', ''))}</li>" for w in x["watch"]) + "</ul></section>")
    return "\n".join(out) + "</div>"


def image(x, base):
    c = x["cover"]
    f = (c.get("art") or {}).get("small") or (c.get("art") or {}).get("file") or (c.get("photo") or {}).get("file")
    return urljoin(base, f) if f else SITE + "settimanale/img/og.png"


def meta(s, attr, key, value):
    pat = rf'<meta {attr}="{re.escape(key)}" content="[^"]*">'
    assert re.search(pat, s), key
    return re.sub(pat, lambda _: f'<meta {attr}="{key}" content="{e(value)}">', s, count=1)


def page(template, lang, x):
    L, d, c = LANG[lang], x["date"], x["cover"]
    base = SITE + L["dir"]
    url = f"{base}numero/{d}/"
    s = template.replace(f'<html lang="{lang}">', f'<html lang="{lang}" data-issue="{d}">', 1)
    s = s.replace('<meta charset="utf-8">\n', '<meta charset="utf-8">\n<base href="../../">\n', 1)
    s = re.sub(r"<title>[^<]*</title>", lambda _: f"<title>{e(c['title'])} — {e(L['name'])}</title>", s, count=1)
    s = meta(s, "name", "description", c["standfirst"])
    s = meta(s, "property", "og:type", "article")
    s = meta(s, "property", "og:title", c["title"])
    s = meta(s, "property", "og:description", c["standfirst"])
    s = meta(s, "property", "og:url", url)
    s = meta(s, "property", "og:image", image(x, base))
    s = re.sub(r'<meta property="og:image:(width|height)" content="[^"]*">\n', "", s)
    for k, v in LANG.items():
        a = f'<link rel="alternate" hreflang="{k}" href="{SITE}{v["dir"]}">'
        assert a in s, a
        s = s.replace(a, f'<link rel="alternate" hreflang="{k}" href="{SITE}{v["dir"]}numero/{d}/">')
    s = s.replace('<link rel="alternate" hreflang="it"', f'<link rel="canonical" href="{url}">\n<link rel="alternate" hreflang="it"', 1)
    s = s.replace('<meta name="twitter:card"', f'<meta property="article:published_time" content="{d}">\n<meta name="twitter:card"', 1)
    # il testo statico serve a chi non esegue JavaScript; con JavaScript resta nascosto finché la pagina non lo sostituisce
    s = s.replace("<style>\n", "<style>\n.js .static{display:none}\n", 1)
    s = s.replace("<script>\n", "<script>\ndocument.documentElement.classList.add('js');\n", 1)
    assert '<main id="app"></main>' in s
    return s.replace('<main id="app"></main>', f'<main id="app">\n{static_body(x, L)}\n</main>', 1)


def main():
    for lang, L in LANG.items():
        template = (ROOT / L["dir"] / "index.html").read_text()
        issues = json.loads((ROOT / L["dir"] / "data/issues.json").read_text())["issues"]
        shutil.rmtree(ROOT / L["dir"] / "numero", ignore_errors=True)
        for x in issues:
            out = ROOT / L["dir"] / "numero" / x["date"] / "index.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(page(template, lang, x))
        print(f"{L['dir']}numero/: {len(issues)} pagine")


if __name__ == "__main__":
    main()
