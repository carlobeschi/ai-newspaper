#!/usr/bin/env python3
"""Audit degli archivi del Quotidiano e del Settimanale, per il memo MEMO.md.

Uso, dalla radice del repository:
    python3 decisione/audit.py > decisione/AUDIT.md

Legge quotidiano/data/issues.json, en/quotidiano/data/issues.json,
settimanale/data/issues.json e en/settimanale/data/issues.json e stampa un report
in Markdown. Solo libreria standard.
"""
import json
import re
from collections import Counter, defaultdict
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINK = re.compile(r"\]\((https?://[^)\s]+)\)")
SIDE = {"In breve", "Weak signals", "What's hot on Twitter"}


def load(rel):
    p = ROOT / rel
    if not p.exists():
        return []
    return sorted(json.loads(p.read_text())["issues"], key=lambda x: x["date"])


def d(iso):
    return date.fromisoformat(iso)


def norm(u):
    u = u.split("#")[0].rstrip("/")
    u = re.sub(r"[?&](utm_[^=&]+|ref|source)=[^&]*", "", u)
    return u.replace("://www.", "://").lower()


def words(s):
    return len(re.findall(r"\w+", s))


def leads(md):
    """Titoli in grassetto delle sezioni principali, in ordine."""
    out, section = [], None
    for line in md.split("\n"):
        line = line.strip()
        if line.startswith("## "):
            section = line[3:].strip()
        m = re.match(r"^\*\*(.+)\*\*$", line)
        if m and section and section not in SIDE:
            out.append(m.group(1))
    return out


def gaps(dates):
    ds = sorted(d(x) for x in dates)
    out, cur = [], ds[0]
    have = set(ds)
    while cur <= ds[-1]:
        if cur not in have:
            out.append(cur)
        cur += timedelta(days=1)
    return out


def runs(days):
    """[(inizio, fine)] di giorni consecutivi."""
    out = []
    for x in days:
        if out and x - out[-1][1] == timedelta(days=1):
            out[-1][1] = x
        else:
            out.append([x, x])
    return out


def weekly_sources(issue):
    urls = [b.get("url") for b in issue.get("brief", []) if b.get("url")]
    for a in [issue.get("cover", {}), *issue.get("features", []), issue.get("opinion", {}), *issue.get("society", [])]:
        urls += [s["url"] for s in a.get("sources", []) if s.get("url")]
    return urls


def layers(issue):
    op = issue.get("opinion") or {}
    cov = issue.get("cover") or {}
    return {
        "copertina": bool(cov.get("body")),
        "approfondimenti": len(issue.get("features", [])),
        "commento": bool(op.get("body")),
        "un'altra lettura": bool((op.get("counter") or {}).get("body")),
        "copertina illustrata": bool(cov.get("art")),
        "nota di Carlo": bool([p for p in (issue.get("note") or {}).get("body", []) if p]),
    }


def pct(a, b):
    return f"{100 * a / b:.0f}%" if b else "n/d"


def main():
    qi, qe = load("quotidiano/data/issues.json"), load("en/quotidiano/data/issues.json")
    si, se = load("settimanale/data/issues.json"), load("en/settimanale/data/issues.json")
    p = print

    p("# Audit degli archivi\n")
    p("Generato da `python3 decisione/audit.py`. Le date del Quotidiano sono i giorni di ricezione della newsletter.\n")

    # 1. Volumi
    total = len(qi) + len(qe) + len(si) + len(se)
    daily = len(qi) + len(qe)
    p("## 1. Volumi\n")
    p("| Archivio | Edizioni | Dal | Al |\n|---|---|---|---|")
    for name, xs in [("Quotidiano (it)", qi), ("Quotidiano (en)", qe), ("Settimanale (it)", si), ("Settimanale (en)", se)]:
        p(f"| {name} | {len(xs)} | {xs[0]['date'] if xs else '-'} | {xs[-1]['date'] if xs else '-'} |")
    p(f"\nIl Quotidiano è **{daily} su {total}** uscite ({pct(daily, total)}).\n")

    # 2. Buchi nel calendario
    p("## 2. Buchi nel calendario del Quotidiano italiano\n")
    g = gaps([x["date"] for x in qi])
    if g:
        for a, b in runs(g):
            n = (b - a).days + 1
            p(f"- {a.isoformat()}" + (f" → {b.isoformat()}" if b != a else "") + f" ({n} giorn{'o' if n == 1 else 'i'})")
        p(f"\nTotale giorni mancanti: **{len(g)}** su {(d(qi[-1]['date']) - d(qi[0]['date'])).days + 1}.\n")
    else:
        p("Nessun buco.\n")

    # 3. Copertura inglese
    p("## 3. Copertura dell'edizione inglese\n")
    it_dates = {x["date"] for x in qi}
    en_dates = {x["date"] for x in qe}
    since = min(en_dates) if en_dates else None
    it_since = sorted(x for x in it_dates if since and x >= since)
    p(f"- Edizioni inglesi: **{len(en_dates)}** su {len(it_dates)} italiane in tutto; "
      f"dal {since} (inizio dell'inglese): {len(en_dates & set(it_since))} su {len(it_since)}.")
    miss = sorted(set(it_since) - en_dates)
    if miss:
        p(f"- Giorni italiani senza inglese dopo il {since}: {', '.join(miss)}")
    p()

    # 4. Foto e poster di ripiego
    p("## 4. Immagine d'apertura del Quotidiano italiano\n")
    kind = Counter()
    rows = []
    for x in qi:
        ph = x.get("photo") or {}
        k = ("poster generato" if ph.get("generated") else
             "illustrazione (Midjourney)" if ph.get("illustration") else
             f"foto ({ph.get('source', '?')})" if ph else "nessuna")
        kind[k] += 1
        rows.append((x["date"], k))
    for k, n in kind.most_common():
        p(f"- {k}: {n}")
    last = rows[-12:]
    p(f"\nUltime 12 edizioni: **{sum(1 for _, k in last if k == 'poster generato')}** con poster generato di ripiego.\n")
    p("| Data | Apertura |\n|---|---|")
    for r in reversed(last):
        p(f"| {r[0]} | {r[1]} |")
    p()

    # 5. Parole per edizione
    p("## 5. Parole per edizione\n")
    for name, xs, f in [("Quotidiano (it)", qi, lambda x: words(x["markdown"])),
                        ("Quotidiano (en)", qe, lambda x: words(x["markdown"])),
                        ("Settimanale (it)", si, lambda x: words(json.dumps(x, ensure_ascii=False))),
                        ("Settimanale (en)", se, lambda x: words(json.dumps(x, ensure_ascii=False)))]:
        if xs:
            ws = [f(x) for x in xs]
            p(f"- {name}: media {sum(ws) // len(ws)}, min {min(ws)}, max {max(ws)}")
    p("\n(Per il Settimanale si contano tutte le parole del JSON del numero, chiavi comprese: è una stima per eccesso.)\n")

    # 6. Fonti e titoli ripetuti nel Quotidiano
    p("## 6. Ripetizioni nel Quotidiano italiano\n")
    seen = defaultdict(list)
    for x in qi:
        for u in set(norm(u) for u in LINK.findall(x["markdown"])):
            seen[u].append(x["date"])
    rep = {u: ds for u, ds in seen.items() if len(ds) > 1}
    n_links = len(seen)
    p(f"- Link distinti: {n_links}; usati in più di un'edizione: **{len(rep)}** ({pct(len(rep), n_links)}).")
    consec = [(u, ds) for u, ds in rep.items()
              if any((d(b) - d(a)).days == 1 for a, b in zip(sorted(ds), sorted(ds)[1:]))]
    p(f"- Di questi, ripresi in due edizioni di giorni consecutivi: **{len(consec)}**.\n")
    for u, ds in sorted(consec, key=lambda t: max(t[1]), reverse=True)[:15]:
        p(f"  - {', '.join(sorted(ds))}: {u}")
    p()
    # titoli d'apertura simili tra due edizioni consecutive
    p("Coppie di edizioni consecutive che condividono almeno un link:\n")
    pairs = 0
    for a, b in zip(qi, qi[1:]):
        if (d(b["date"]) - d(a["date"])).days != 1:
            continue
        la = set(norm(u) for u in LINK.findall(a["markdown"]))
        lb = set(norm(u) for u in LINK.findall(b["markdown"]))
        common = la & lb
        if common:
            pairs += 1
            p(f"- {a['date']} e {b['date']}: {len(common)} link in comune")
    p(f"\nTotale: {pairs} coppie.\n")
    # stessa notizia con link diversi: titoli di edizioni consecutive con almeno due nomi propri in comune
    p("Probabile stessa notizia in edizioni consecutive (titoli delle sezioni principali con almeno due nomi propri o cifre in comune; euristica, qualche falso positivo):\n")
    names = lambda t: {w for w in re.findall(r"\b(?:[A-Z][\w.-]+|\d[\d.,]*)", t)} - {"Il", "La", "Le", "Lo", "Gli", "I", "Un", "Una", "AI", "IA"}
    same = 0
    for a, b in zip(qi, qi[1:]):
        if (d(b["date"]) - d(a["date"])).days != 1:
            continue
        for ta in leads(a["markdown"]):
            for tb in leads(b["markdown"]):
                if len(names(ta) & names(tb)) >= 2:
                    same += 1
                    p(f"- {a['date']} «{ta}» / {b['date']} «{tb}»")
    p(f"\nTotale: {same} coppie di titoli da controllare a occhio.\n")

    # 7. Fonti del Settimanale già nel Quotidiano
    p("## 7. Fonti del Settimanale già nel Quotidiano della stessa settimana\n")
    p("| Numero | Settimana | Fonti | Già nel Quotidiano |\n|---|---|---|---|")
    for e in si:
        lo, hi = d(e["from"]) + timedelta(days=1), d(e["to"]) + timedelta(days=1)
        week = set()
        for x in qi:
            if lo <= d(x["date"]) <= hi:
                week |= set(norm(u) for u in LINK.findall(x["markdown"]))
        src = set(norm(u) for u in weekly_sources(e))
        hit = len(src & week)
        p(f"| {e['n']} | {e['range']} | {len(src)} | {hit} ({pct(hit, len(src))}) |")
    p()

    # 8. Strati editoriali del Settimanale
    p("## 8. Strati editoriali di ogni numero del Settimanale\n")
    keys = list(layers(si[0]).keys()) if si else []
    p("| Numero | " + " | ".join(keys) + " |\n|---|" + "---|" * len(keys))
    for e in si:
        L = layers(e)
        p(f"| {e['n']} | " + " | ".join(str(L[k]) if isinstance(L[k], int) and not isinstance(L[k], bool)
                                        else ("sì" if L[k] else "no") for k in keys) + " |")
    p()

    # 9. Dipendenze dai dati del Quotidiano
    p("## 9. File del sito che leggono i dati del Quotidiano\n")
    pat = re.compile(r"quotidiano/(data/issues\.json|feed\.xml)|DAILY|dailyLink")
    for f in sorted(ROOT.rglob("*")):
        if f.is_file() and f.suffix in {".html", ".js", ".py", ".yml"} and ".git" not in f.parts and f.name != "audit.py":
            hits = sorted({m.group(0) for m in pat.finditer(f.read_text(errors="ignore"))})
            if hits:
                p(f"- `{f.relative_to(ROOT)}`: {', '.join(hits)}")
    p("\nPer questo `quotidiano/` e `en/quotidiano/` vanno congelati, non cancellati.")


if __name__ == "__main__":
    main()
