#!/usr/bin/env python3
"""Controlla i data/issues.json del Quotidiano e del Settimanale (italiano e inglese).

Uso: python3 scripts/check.py   (dalla radice del repository)
Esce con codice 1 ed elenca i problemi se un file non si legge, mancano campi obbligatori,
le date sono ripetute o fuori ordine, o un'immagine citata non esiste. Lo lancia la GitHub
Action .github/workflows/check.yml; conviene lanciarlo anche prima di ogni commit dei dati.
"""
import json
import re
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from feeds import parse_daily  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
errors = []


def err(where, msg):
    errors.append(f"{where}: {msg}")


def load(rel):
    try:
        issues = json.loads((ROOT / rel).read_text())["issues"]
    except (OSError, ValueError, KeyError, TypeError) as e:
        err(rel, f"non si legge ({e.__class__.__name__}: {e})")
        return None
    if not isinstance(issues, list) or not issues:
        err(rel, '"issues" deve essere una lista non vuota')
        return None
    return issues


def is_text(v):
    return isinstance(v, str) and v.strip() != ""


def is_paragraphs(v):
    return isinstance(v, list) and v and all(is_text(p) for p in v)


def check_dates(rel, issues):
    dates = []
    for i, x in enumerate(issues):
        d = x.get("date") if isinstance(x, dict) else None
        try:
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", d):
                raise ValueError
            date.fromisoformat(d)
        except (TypeError, ValueError):
            err(f"{rel} #{i}", f"date non valida: {d!r} (serve YYYY-MM-DD)")
            continue
        dates.append(d)
    if len(set(dates)) != len(dates):
        err(rel, "date ripetute: " + ", ".join(sorted({d for d in dates if dates.count(d) > 1})))
    if dates != sorted(dates, reverse=True):
        err(rel, "le edizioni devono essere in ordine dalla più recente")
    return dates


def check_file(rel, where, page_dir, f):
    if not is_text(f):
        err(where, "manca il file dell'immagine")
    elif not re.match(r"^https?://", f) and not (ROOT / page_dir / f).resolve().is_file():
        err(where, f"immagine inesistente: {f}")


def check_photo(rel, where, page_dir, ph):
    if ph is None:
        return
    if not isinstance(ph, dict):
        err(where, "photo deve essere un oggetto")
        return
    check_file(rel, where, page_dir, ph.get("file"))
    if "alt" not in ph:
        err(where, "photo senza alt")


def check_url(where, u):
    if not (isinstance(u, str) and re.match(r"^https?://\S+$", u)):
        err(where, f"url non valido: {u!r}")


def check_daily(rel):
    page_dir = str(Path(rel).parent.parent)
    issues = load(rel)
    if issues is None:
        return []
    dates = check_dates(rel, issues)
    for x in issues:
        w = f"{rel} {x.get('date', '?')}"
        if not is_text(x.get("markdown")):
            err(w, "manca markdown")
        elif not parse_daily(x["markdown"]):
            err(w, "nessuna notizia nel markdown (servono sezioni '## ' e titoli in **grassetto**)")
        else:
            for u in re.findall(r"\]\(([^)\s]+)\)", x["markdown"]):
                check_url(w, u)
        check_photo(rel, w + " photo", page_dir, x.get("photo"))
    return dates


def check_article(w, a, page_dir, rel, keys=("id", "title", "standfirst")):
    if not isinstance(a, dict):
        err(w, "deve essere un oggetto")
        return
    for k in keys:
        if not is_text(a.get(k)):
            err(w, f"manca {k}")
    if not is_paragraphs(a.get("body")):
        err(w, "body deve essere una lista di paragrafi")
    for j, s in enumerate(a.get("sources") or []):
        if not isinstance(s, dict) or not is_text(s.get("label")):
            err(f"{w} sources[{j}]", "manca label")
        else:
            check_url(f"{w} sources[{j}]", s.get("url"))
    check_photo(rel, w + " photo", page_dir, a.get("photo"))
    art = a.get("art")
    if art is not None:
        check_file(rel, w + " art", page_dir, art.get("file") if isinstance(art, dict) else None)
        if isinstance(art, dict) and "small" in art:
            check_file(rel, w + " art.small", page_dir, art["small"])


def check_weekly(rel):
    page_dir = str(Path(rel).parent.parent)
    issues = load(rel)
    if issues is None:
        return []
    dates = check_dates(rel, issues)
    ns = [x.get("n") for x in issues if isinstance(x, dict)]
    if not all(isinstance(n, int) for n in ns) or ns != sorted(set(ns), reverse=True):
        err(rel, f"i numeri n devono essere interi, unici e decrescenti: {ns}")
    for x in issues:
        w = f"{rel} {x.get('date', '?')}"
        for k in ("range", "from", "to"):
            if not is_text(x.get(k)):
                err(w, f"manca {k}")
        for k in ("brief", "features", "numbers", "society", "watch"):
            if not isinstance(x.get(k), list):
                err(w, f"{k} deve essere una lista (anche vuota)")
        arts = [("cover", x.get("cover"))]
        arts += [(f"features[{j}]", a) for j, a in enumerate(x.get("features") or [])]
        arts += [("opinion", x.get("opinion"))]
        for name, a in arts:
            check_article(f"{w} {name}", a, page_dir, rel)
        ids = [a.get("id") for _, a in arts if isinstance(a, dict)]
        if len(set(ids)) != len(ids):
            err(w, f"id dei pezzi ripetuti: {ids}")
        counter = (x.get("opinion") or {}).get("counter")
        if counter is not None and not (isinstance(counter, dict) and is_text(counter.get("title"))
                                        and is_paragraphs(counter.get("body"))):
            err(w, "opinion.counter deve avere title e body (lista di paragrafi)")
        for j, s in enumerate(x.get("society") or []):
            check_article(f"{w} society[{j}]", s, page_dir, rel, keys=("id", "title"))
        for j, b in enumerate(x.get("brief") or []):
            if not isinstance(b, dict) or not is_text(b.get("title")):
                err(f"{w} brief[{j}]", "manca title")
            elif b.get("url") is not None:
                check_url(f"{w} brief[{j}]", b["url"])
        note = x.get("note")
        if note is not None and not (isinstance(note, dict) and isinstance(note.get("body"), list)
                                     and all(is_text(p) for p in note["body"])):
            err(w, 'note deve essere {"body": ["paragrafo", ...]}')
    return dates


def main():
    q_it = check_daily("quotidiano/data/issues.json")
    q_en = check_daily("en/quotidiano/data/issues.json")
    s_it = check_weekly("settimanale/data/issues.json")
    s_en = check_weekly("en/settimanale/data/issues.json")
    if q_it and q_en and set(q_en) - set(q_it):
        err("en/quotidiano", "edizioni inglesi senza l'italiana: " + ", ".join(sorted(set(q_en) - set(q_it))))
    if s_it and s_en and set(s_it) != set(s_en):
        diff = sorted(set(s_it) ^ set(s_en))
        err("settimanale", "numeri presenti in una sola lingua: " + ", ".join(diff))
    if errors:
        print(f"{len(errors)} problemi:")
        print("\n".join(f"- {e}" for e in errors))
        return 1
    print(f"OK: Quotidiano {len(q_it)} + {len(q_en)}, Settimanale {len(s_it)} + {len(s_en)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
