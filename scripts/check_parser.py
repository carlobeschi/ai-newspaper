#!/usr/bin/env python3
"""Controlla che parse_daily di scripts/feeds.py e parse() di quotidiano/index.html leggano
il markdown di ogni edizione allo stesso modo (sezioni, titoli, numerazione, testo).

Uso: python3 scripts/check_parser.py   (dalla radice del repository; serve node)
"""
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from feeds import parse_daily, plain  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
html = (ROOT / "quotidiano/index.html").read_text()
start = html.index("function parse(md) {")
js_parse = html[start:html.index("\n}\n", start) + 3]
# solo i campi strutturali: le dipendenze per sommario, perché conta e argomenti restano vuote
js = ("const WHY = /$^/, TOPICS = [], plain = s => s;\n" + js_parse +
      "\nconst mds = JSON.parse(require('fs').readFileSync(0, 'utf8'));\n"
      "console.log(JSON.stringify(mds.map(md => parse(md).sections.flatMap(s => s.items)"
      ".map(i => ({title: i.title, k: i.k, section: i.section, text: i.text})))));\n")

errors = 0
for rel in ("quotidiano/data/issues.json", "en/quotidiano/data/issues.json"):
    issues = json.loads((ROOT / rel).read_text())["issues"]
    out = subprocess.run(["node", "-e", js], input=json.dumps([x["markdown"] for x in issues]),
                         capture_output=True, text=True, check=True).stdout
    for x, js_items in zip(issues, json.loads(out)):
        py = [(i["title"], i["k"], i["section"], i["text"]) for i in parse_daily(x["markdown"])]
        jv = [(i["title"], i["k"], i["section"], plain(i["text"]).strip()) for i in js_items]
        if py != jv:
            errors += 1
            diff = next((p, j) for p, j in zip(py + [None] * len(jv), jv + [None] * len(py)) if p != j)
            print(f"{rel} {x['date']}: feeds.py e la pagina leggono diversamente\n  py: {diff[0]}\n  js: {diff[1]}")
if errors:
    sys.exit(1)
print("OK: feeds.py e quotidiano/index.html leggono il markdown allo stesso modo")
