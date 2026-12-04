#!/usr/bin/env python3
"""Genera i feed RSS del Quotidiano e del Settimanale (italiano e inglese) dai rispettivi data/issues.json.

Uso: python3 scripts/feeds.py   (dalla radice del repository)
Scrive quotidiano/feed.xml, settimanale/feed.xml e i feed inglesi in en/. Lo lancia anche la GitHub Action
.github/workflows/feeds.yml a ogni modifica dei dati.
"""
import json
import re
from datetime import datetime, timezone
from email.utils import format_datetime
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://carlobeschi.github.io/ai-newspaper/"
MESI = ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio",
        "agosto", "settembre", "ottobre", "novembre", "dicembre"]
GIORNI = ["lunedì", "martedì", "mercoledì", "giovedì", "venerdì", "sabato", "domenica"]
MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
SIDE = {"In breve", "Weak signals", "What's hot on Twitter"}


def day_it(iso):
    d = datetime.fromisoformat(iso)
    return f"{GIORNI[d.weekday()]} {d.day} {MESI[d.month - 1]} {d.year}"


def day_en(iso):
    d = datetime.fromisoformat(iso)
    return f"{DAYS[d.weekday()]} {d.day} {MONTHS[d.month - 1]} {d.year}"


def pub_date(iso, hour):
    return format_datetime(datetime.fromisoformat(iso).replace(hour=hour, tzinfo=timezone.utc))


def plain(s):
    return re.sub(r"\[([^\]]+)\]\([^)\s]+\)", r"\1", s)


def parse_daily(md):
    """Stesse regole di quotidiano/index.html: k conta i titoli in grassetto in ordine."""
    items, section, k, cur = [], None, 0, None
    for raw in md.split("\n"):
        line = raw.strip()
        if line.startswith("## "):
            section, cur = line[3:].strip(), None
            continue
        if section is None:
            continue
        if not line:
            cur = None
            continue
        m = re.match(r"^\*\*(.+)\*\*$", line)
        if m:
            cur = {"title": m.group(1), "k": k, "section": section, "body": ""}
            items.append(cur)
            k += 1
            continue
        if line.startswith("- "):
            continue
        if cur is not None:
            cur["body"] += (" " if cur["body"] else "") + line
    for i in items:
        body = re.split(r"\s—\s(?:fonti:|\[fonte\])", i["body"])[0]
        body = re.sub(r"\s\[[^\]]+\]\([^)]+\)\s*$", "", body)
        i["text"] = plain(body).strip()
    return items


def rss(title, link, desc, items, lang="it"):
    out = ['<?xml version="1.0" encoding="utf-8"?>',
           '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">', "<channel>",
           f"<title>{escape(title)}</title>", f"<link>{link}</link>",
           f'<atom:link href="{link}feed.xml" rel="self" type="application/rss+xml"/>',
           f"<description>{escape(desc)}</description>", f"<language>{lang}</language>"]
    for it in items:
        out += ["<item>", f"<title>{escape(it['title'])}</title>", f"<link>{escape(it['link'])}</link>",
                f'<guid isPermaLink="false">{escape(it["guid"])}</guid>', f"<pubDate>{it['date']}</pubDate>",
                f"<description>{escape(it['html'])}</description>", "</item>"]
    out += ["</channel>", "</rss>", ""]
    return "\n".join(out)


# Testi dei feed per lingua: "dir" è la cartella del giornale rispetto alla radice del sito.
DAILY = {
    "it": {"dir": "quotidiano/", "guid": "quotidiano", "day": day_it, "in": "In questa edizione:",
           "title": "Il Quotidiano dell'AI",
           "desc": "Archivio, nov–dic 2026: le notizie sull'intelligenza artificiale giorno per giorno. "
                   "Ora la domenica c'è il Settimanale dell'AI.",
           "end_title": "Il Quotidiano dell'AI ora è un archivio: la domenica c'è il Settimanale",
           "end": ("<p>Il Quotidiano è uscito dal 5 novembre al 4 dicembre 2026 ed è ora un archivio: "
                   '<a href="{base}">le edizioni restano tutte online</a>.</p>'
                   "<p>Le notizie di ogni giorno sono nel Daily Brief di PierG. La domenica esce "
                   '<a href="{weekly}">Il Settimanale dell\'AI</a>, con i temi della settimana e una nota di Carlo. '
                   'Il suo feed è <a href="{weekly}feed.xml">{weekly}feed.xml</a>.</p>')},
    "en": {"dir": "en/quotidiano/", "guid": "en-quotidiano", "day": day_en, "in": "In this edition:",
           "title": "The AI Daily",
           "desc": "Archive, Nov–Dec 2026: artificial intelligence news day by day. "
                   "On Sundays there is now AI Weekly.",
           "end_title": "The AI Daily is now an archive: on Sundays there is AI Weekly",
           "end": ("<p>The AI Daily came out from 17 November to 4 December 2026 and is now an archive: "
                   '<a href="{base}">every edition stays online</a>.</p>'
                   "<p>The day's news is in PierG's Daily Brief (in Italian). On Sundays there is "
                   '<a href="{weekly}">AI Weekly</a>, with the themes of the week and a note by Carlo. '
                   'Its feed is <a href="{weekly}feed.xml">{weekly}feed.xml</a>.</p>')},
}
WEEKLY = {
    "it": {"dir": "settimanale/", "guid": "settimanale", "n": "N.", "in": "In questo numero:",
           "title": "Il Settimanale dell'AI",
           "desc": "Il riassunto ragionato della settimana dell'intelligenza artificiale, ogni domenica."},
    "en": {"dir": "en/settimanale/", "guid": "en-settimanale", "n": "No.", "in": "In this issue:",
           "title": "AI Weekly",
           "desc": "The week in artificial intelligence, explained, every Sunday."},
}


def daily(lang):
    t = DAILY[lang]
    base = SITE + t["dir"]
    weekly_base = SITE + WEEKLY[lang]["dir"]
    issues = json.loads((ROOT / t["dir"] / "data/issues.json").read_text())["issues"]
    issues.sort(key=lambda x: x["date"], reverse=True)
    items = []
    for x in issues[:30]:
        stories = parse_daily(x["markdown"])
        main = [s for s in stories if s["section"] not in SIDE] or stories
        if not main:
            continue
        lead = main[0]
        lis = "".join(f'<li><a href="{base}#n-{x["date"]}-{s["k"]}">{escape(s["title"])}</a></li>' for s in stories)
        items.append({
            "title": f"{t['day'](x['date'])[:1].upper()}{t['day'](x['date'])[1:]}: {lead['title']}",
            "link": f"{base}#e-{x['date']}", "guid": f"{t['guid']}-{x['date']}",
            "date": pub_date(x["date"], 6),
            "html": f"<p>{escape(lead['text'])}</p><p>{t['in']}</p><ul>{lis}</ul>",
        })
    # Il Quotidiano è fermo dal 4 dicembre 2026: l'ultima voce porta gli iscritti al Settimanale.
    items.insert(0, {
        "title": t["end_title"], "link": weekly_base, "guid": f"{t['guid']}-archivio-2026-12-04",
        "date": pub_date("2026-12-04", 18),
        "html": t["end"].format(base=base, weekly=weekly_base),
    })
    (ROOT / t["dir"] / "feed.xml").write_text(rss(t["title"], base, t["desc"], items, lang))


def weekly(lang):
    t = WEEKLY[lang]
    base = SITE + t["dir"]
    issues = json.loads((ROOT / t["dir"] / "data/issues.json").read_text())["issues"]
    issues.sort(key=lambda x: x["date"], reverse=True)
    items = []
    for e in issues[:30]:
        arts = [e["cover"], *e.get("features", []), e["opinion"]]
        lis = "".join(f'<li><a href="{base}#a-{e["date"]}-{a["id"]}">{escape(a["title"])}</a>: {escape(a["standfirst"])}</li>' for a in arts)
        items.append({
            "title": f"{t['n']} {e['n']}, {e['range']}: {e['cover']['title']}",
            "link": f"{base}#n-{e['date']}", "guid": f"{t['guid']}-{e['date']}",
            "date": pub_date(e["date"], 7),
            "html": f"<p>{escape(e['cover']['standfirst'])}</p><p>{t['in']}</p><ul>{lis}</ul>",
        })
    (ROOT / t["dir"] / "feed.xml").write_text(rss(t["title"], base, t["desc"], items, lang))


if __name__ == "__main__":
    for lang in ("it", "en"):
        daily(lang)
        weekly(lang)
