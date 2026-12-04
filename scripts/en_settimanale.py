#!/usr/bin/env python3
"""Costruisce en/settimanale/index.html da settimanale/index.html sostituendo i testi italiani.

Si modifica solo la pagina italiana, poi: python3 scripts/en_settimanale.py (dalla radice del repository).
Con --check non scrive nulla ed esce con 1 se la pagina inglese non è aggiornata (lo usa check.yml).
Se una modifica tocca un testo tradotto, il comando segnala MANCA: va aggiornata la coppia in R.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC, OUT = ROOT / "settimanale/index.html", ROOT / "en/settimanale/index.html"

R = [
('lang="it">',
 'lang="en">'),
("title>Il Settimanale dell'AI<",
 'title>AI Weekly<'),
("Il riassunto ragionato della settimana dell'intelligenza artificiale, ogni domenica. Un'idea di Carlo, generata da Claude, basata sulla newsletter Daily Brief di PierG",
 "The week in artificial intelligence, explained, every Sunday. English edition of Il Settimanale dell'AI"),
('I giornali dell\'AI">\n<meta property="og:title" content="Il Settimanale dell\'AI">\n<meta property="og:description" content="Il riassunto ragionato della settimana dell\'intelligenza artificiale, ogni domenica.">\n<meta property="og:url" content="https://carlobeschi.github.io/ai-newspaper/settimanale/">\n<meta property="og:image" content="https://carlobeschi.github.io/ai-newspaper/settimanale/img/og.png',
 'The AI papers">\n<meta property="og:title" content="AI Weekly">\n<meta property="og:description" content="The week in artificial intelligence, explained, every Sunday.">\n<meta property="og:url" content="https://carlobeschi.github.io/ai-newspaper/en/settimanale/'),
('og:image:width',
 'og:image" content="https://carlobeschi.github.io/ai-newspaper/settimanale/img/og.png">\n<meta property="og:image:width'),
('it_IT',
 'en_GB'),
('title="Il Settimanale dell\'AI" href',
 'title="AI Weekly" href'),
('../assets/icone/s-32',
 '../../assets/icone/s-32'),
('../assets/icone/s-16',
 '../../assets/icone/s-16'),
('../assets/icone/s-180',
 '../../assets/icone/s-180'),
('/assets/fonts',
 '/../assets/fonts'),
('/assets/carta',
 '/../assets/carta'),
("span>Un'idea di Carlo, generata da Claude, basata sulla newsletter Daily Brief di PierG<",
 "span>English edition · an idea by Carlo, written by Claude, based on PierG's Daily Brief<"),
('chi-siamo/">Chi siamo</a><button type="button" class="theme" id="theme" aria-label="Tema della pagina">Tema: auto</button><a href="../en/settimanale/" hreflang="en" lang="en" onclick="this.href=this.href.split(\'#\')[0]+location.hash">English</a><a href="../quotidiano/">Il Quotidiano dell\'AI',
 '../settimanale/" hreflang="it" lang="it" onclick="this.href=this.href.split(\'#\')[0]+location.hash">Italiano</a><button type="button" class="theme" id="theme" aria-label="Page theme">Theme: auto</button><a href="../../quotidiano/">Il Quotidiano dell\'AI (IT)'),
('assets/emblema-128.webp" width="44" height="44" alt="" onerror="this.remove()">Il Settimanale dell\'AI',
 '../assets/emblema-128.webp" width="44" height="44" alt="" onerror="this.remove()">AI Weekly'),
('Caricamento del numero',
 'Loading the issue'),
("/claude|anthropic/.test(location.hostname)?'https://claude.ai/artifact/HHTyMfdodEP7ddvxxWzwyC':location",
 'location'),
('Copertina":"--c-cover","Economia":"--c-econ","Finanza":"--c-fin","Sicurezza":"--c-sec","Il commento":"--c-op","Società',
 'Cover":"--c-cover","Business":"--c-econ","Finance":"--c-fin","Security":"--c-sec","Comment":"--c-op","Society'),
("gennaio','febbraio','marzo','aprile','maggio','giugno','luglio','agosto','settembre','ottobre','novembre','dicembre",
 "January','February','March','April','May','June','July','August','September','October','November','December"),
("domenica','lunedì','martedì','mercoledì','giovedì','venerdì','sabato",
 "Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday"),
('Per approfondire',
 'Further reading'),
('questo articolo"><h4>In questo articolo',
 'this article"><h4>In this article'),
('Un\'altra lettura"><h3>Un\'altra lettura${c.title?\': \'+esc(c.title):\'\'}</h3>${c.body.map(p=>`<p>${esc(p)}</p>`).join(\'\')}<p class="note">L\'obiezione più forte alla tesi del commento, scritta anche questa da Claude per mettere alla prova il ragionamento',
 'Another reading"><h3>Another reading${c.title?\': \'+esc(c.title):\'\'}</h3>${c.body.map(p=>`<p>${esc(p)}</p>`).join(\'\')}<p class="note">The strongest objection to the comment\'s argument, also written by Claude, to put the reasoning to the test'),
(' Foto:',
 ' Photo:'),
('Dalla redazione, sulle newsletter della settimana',
 "From the newsroom, based on the week\\'s newsletters"),
('>Ascolta<',
 '>Listen<'),
('di lettura</span>${listen}<button class="share" type="button" data-id="${id}">Copia il',
 'read</span>${listen}<button class="share" type="button" data-id="${id}">Copy'),
('Numero ${e.n}</b></span><span>${esc(fmt(e.date))}</span><span>Settimana',
 'Issue ${e.n}</b></span><span>${esc(fmt(e.date))}</span><span>Week of'),
('Archivio <select id="pick">${DATA.map(x=>`<option value="${x.date}"${x.date===e.date?\' selected\':\'\'}>N',
 'Archive <select id="pick">${DATA.map(x=>`<option value="${x.date}"${x.date===e.date?\' selected\':\'\'}>No'),
("Capitolo ${i+1} · ${a.section}`})),{a:e.opinion,no:'Il commento",
 "Chapter ${i+1} · ${a.section}`})),{a:e.opinion,no:'Comment"),
('label="Copertina">',
 'label="Cover">'),
('Storia di copertina',
 'Cover story'),
('k">Numero $',
 'k">Issue $'),
('0"><a class="btn" href="#a-${e.date}-${c.id}">Leggi il numero</a><span class="label">Circa ${total} minuti · ${all.length} articoli, ${e.brief.length} brevi</span></div>',
 '0"><a class="btn" href="#a-${e.date}-${c.id}">Read the issue</a><span class="label">About ${total} minutes · ${all.length} articles, ${e.brief.length} briefs</span></div>'),
('cta"><a class="btn" href="#a-${e.date}-${c.id}">Leggi il numero</a><span class="label">Circa ${total} minuti · ${all.length} articoli, ${e.brief.length} brevi</span></div>',
 'cta"><a class="btn" href="#a-${e.date}-${c.id}">Read the issue</a><span class="label">About ${total} minutes · ${all.length} articles, ${e.brief.length} briefs</span></div>'),
('La nota di Carlo"><div class="wrap"><h2>La nota di Carlo',
 'Carlo\'s note"><div class="wrap"><h2>Carlo\'s note'),
('In questo numero"',
 'In this issue"'),
('questo numero</h2><span class="label">${chapters.length} capitoli, poi Società e la settimana in breve',
 'this issue</h2><span class="label">${chapters.length} chapters, then Society and the week in brief'),
('small>di lettura ',
 'small>read '),
('La settimana in breve',
 'The week in brief'),
('I numeri della settimana',
 'The week in numbers'),
('Società</h2><span class="label">L\'AI fuori dagli uffici',
 'Society</h2><span class="label">AI beyond the office'),
('Da tenere d\'occhio</h2><span class="label">La prossima settimana',
 'Watch list</h2><span class="label">The week ahead'),
('assets/illustrazione-640.webp" width="640" height="640" loading="lazy" alt="Illustrazione: una macchina da stampa costruttivista con un grande disco rosso',
 '../assets/illustrazione-640.webp" width="640" height="640" loading="lazy" alt="Illustration: a constructivist printing press with a large red disc'),
('h4>Chi siamo<',
 'h4>About<'),
("Il Settimanale dell'AI è un'idea di Carlo, generata da Claude e basata sulla newsletter Daily Brief di PierG. Ogni numero rilegge le newsletter della settimana, sceglie i temi che tornano più spesso e li racconta in approfondimenti. Il commento è un'analisi di Claude e lo dichiara, e sotto ha sempre un'altra lettura che ne mette alla prova la tesi",
 "AI Weekly is an idea by Carlo, written by Claude and based on PierG's Daily Brief newsletter. Each issue rereads the week's newsletters, picks the themes that come up most often and tells them in longer pieces. The comment is Claude's own analysis and says so, and it is always followed by another reading that tests its argument"),
('I fatti vengono dalle newsletter e dalle fonti citate in fondo a ogni pezzo. Sotto la copertina c\'è la nota di Carlo, scritta da lui. Le notizie di ogni giorno sono nel Daily Brief di PierG; <a href="../quotidiano/">Il Quotidiano dell\'AI</a> è l\'archivio di novembre e dicembre 2026. Per ricevere il Daily Brief, chiedi a PierG. Per seguire il Settimanale con un lettore di notizie c\'è il <a href="feed.xml">feed RSS</a>; per leggerlo su carta, stampa la pagina. <a href="../chi-siamo/">Tutto su come è fatto',
 'This is the English edition of <a href="../../settimanale/">Il Settimanale dell\'AI</a>. The text is our own: it is written from the Italian edition and, where the original English source can be read, checked against it. Facts come from the newsletters and the sources listed under each piece. Under the cover there is Carlo\'s note, written by him. The daily news is in PierG\'s Daily Brief; <a href="../quotidiano/">The AI Daily</a> is the archive for November and December 2026. To follow AI Weekly in a news reader there is the <a href="feed.xml">RSS feed'),
('Foto di questo numero',
 'Photos in this issue'),
("mancano ${left} min`:'ultime righe",
 "${left} min left`:'last lines"),
("b.textContent='Ascolta'}",
 "b.textContent='Listen'}"),
('^it/i',
 '^en/i'),
('Ferma la lettura',
 'Stop reading'),
('it-IT',
 'en-GB'),
("btn.textContent='Ascolta'};",
 "btn.textContent='Listen'};"),
("chiaro',dark:'scuro",
 "light',dark:'dark"),
("'Tema:",
 "'Theme:"),
('copiato',
 'copied'),
("fetch('../quotidiano/data/issues.json',{cache:'no-store'}",
 'Promise.resolve(null'),
('Non riesco a caricare il numero. Ricarica la pagina',
 'Could not load the issue. Please reload the page'),
]


def build():
    s, missing = SRC.read_text(), []
    for a, b in R:
        if a not in s:
            missing.append(a)
        s = s.replace(a, b)
    return s, missing


if __name__ == "__main__":
    s, missing = build()
    for a in missing:
        print("MANCA:", a[:90].replace("\n", " "))
    if "--check" in sys.argv:
        if missing or s != OUT.read_text():
            print("en/settimanale/index.html non corrisponde a settimanale/index.html: lancia python3 scripts/en_settimanale.py")
            sys.exit(1)
        print("OK: en/settimanale/index.html è aggiornata")
    else:
        OUT.write_text(s)
        sys.exit(1 if missing else 0)
