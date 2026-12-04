# Fermare il Quotidiano, tenere il Settimanale

*Memo di decisione · 4 dicembre 2026 · English: [MEMO.en.md](MEMO.en.md)*

## Raccomandazione

**Ferma il Quotidiano (italiano e inglese) da domenica 6 dicembre 2026. Tieni il Settimanale e aggiungici una tua nota di poche righe. Congela l'archivio del Quotidiano senza cancellarlo. Il 3 gennaio 2027 guarda i numeri e decidi se il Settimanale merita di continuare.**

La decisione si può annullare: per riattivare il Quotidiano basta rimettere in funzione l'attività pianificata.

## Perché

**1. Il Quotidiano non aggiunge testo.** La pagina «Chi siamo» lo dice chiaramente: «I testi sono quelli della newsletter» (`chi-siamo/index.html:83`). Il Quotidiano rimette in pagina il *Daily Brief* di PierG, che i suoi iscritti ricevono già per email. Non è slop inventato, è un doppione fedele. Chi vuole quelle notizie ha già la fonte originale.

**2. È quasi tutto il lavoro e quasi nessuna delle idee.** In un mese sono uscite 26 edizioni del Quotidiano in italiano e 13 in inglese, contro 4 + 4 numeri del Settimanale. Il Quotidiano è l'**83% di ciò che esce** (39 su 47). La parte editoriale invece è tutta nel Settimanale: scegliere i temi, scrivere copertina e approfondimenti, il commento e «Un'altra lettura» che ne contesta la tesi.

**3. Il Quotidiano va avanti da solo, e si vede.** Dati dagli archivi:
- in 11 delle ultime 12 edizioni italiane l'apertura è il poster generato di ripiego, non una foto. Il poster esce quando `scripts/foto.py` non trova nulla, e nessuno sceglie;
- dal 27 al 30 novembre mancano 4 giorni;
- l'edizione inglese copre 13 giorni su 26;
- le stesse notizie tornano un giorno dopo l'altro: Jensen Huang e i chip finiti in Cina sono sia nell'edizione del 3 sia in quella del 4 dicembre, e lo stesso vale per Gemini 4 Live.

È quello che descrivi tu: qualcosa che si fa perché è facile.

**4. I lettori si fidano meno dell'AI senza persone.** Reuters Institute, *Digital News Report* 2025: solo il 12% si sente a proprio agio con notizie fatte interamente dall'AI. La quota sale al 43% per notizie fatte da persone con l'aiuto dell'AI e al 62% per notizie fatte solo da giornalisti. Il Quotidiano, con 0–5 minuti tuoi al giorno, sta nella fascia del 12%. Un Settimanale con una tua scelta visibile si sposta verso la fascia del 43%.

**5. Pubblicare meno spesso di solito non danneggia.** Nel benchmark MailerLite chi invia ogni giorno ha in media il 30,0% di aperture, chi invia ogni settimana il 33,2%. Danny Brown è passato a una sola newsletter la domenica e ha guadagnato 3–4 punti di aperture. HubSpot ha unito l'email quotidiana e quella settimanale in un'unica iscrizione. Sono casi aneddotici, ma nessuno mostra un danno.

**6. Corrisponde a quello che hai detto.** Vuoi «real readers, personal usefulness, showcasing design and AI craft». Il Quotidiano oggi non ti dà nessuna delle tre: niente lettori misurabili, tu stesso lo leggi poco, e per mostrare il design bastano le 26 edizioni già fatte. Il Settimanale è dove dici che c'è «a bit of curation». Fermare il Quotidiano ti lascia, parole tue, «focusing on what matters».

## Cosa si perde

Poco, e lo si può recuperare:
- **il design a manifesto** (un colore per giorno, la foto d'apertura): resta visibile nell'archivio congelato, che diventa il portfolio;
- **i rimandi «nel Quotidiano →» del Settimanale**: funzionano ancora per i numeri fino al 29 novembre. Da quelli nuovi spariscono da soli, perché il Settimanale tratta il Quotidiano come facoltativo (`settimanale/index.html`, commento «il Quotidiano è facoltativo»);
- **l'abitudine quotidiana** come esperimento: l'hai già fatto, e hai detto che ti ha insegnato qualcosa.

## Checklist di chiusura (circa 30 minuti)

1. **Disattiva l'attività pianificata di Claude** che ogni mattina aggiunge l'edizione (README, riga 18), per l'italiano e per l'inglese. È l'unico passo indispensabile e sta fuori dal repo.
2. **Non cancellare** `quotidiano/`, `en/quotidiano/` e `quotidiano/feed.xml`: la home (`assets/home.js:24`) e il Settimanale leggono quei dati. Congelati non si rompono.
3. In cima a `quotidiano/index.html` e `en/quotidiano/index.html` aggiungi una riga: *«Il Quotidiano è uscito dal 5 novembre al 4 dicembre 2026 ed è ora un archivio. Le notizie di ogni giorno sono nel Daily Brief di PierG; la domenica c'è il Settimanale.»*
4. In `chi-siamo/index.html:83` e `:97` (e nelle righe corrispondenti di `en/chi-siamo/`) cambia «Ogni mattina» in «Archivio, nov–dic 2026». Fai lo stesso con `og:description` in `index.html:10` e `en/index.html:10` («ogni mattina» / «every morning») e con la card del Quotidiano nella home.
5. In `assets/home.js:30` l'etichetta «Oggi in apertura» diventerebbe falsa: cambiala in «L'ultima edizione».
6. Aggiungi un'ultima voce al feed RSS del Quotidiano che rimanda al Settimanale, così chi è iscritto lo scopre.
7. Settimanale: sotto la copertina aggiungi **«La nota di Carlo»**, 2–3 righe tue: perché questo tema, cosa ne pensi, cosa togli. Sono 10 minuti a settimana ed è lo strato umano che oggi manca.

## Come misurare (prima di decidere di nuovo)

Oggi «nessuno legge» è un'impressione: nel sito non ci sono statistiche. Aggiungi **GoatCounter**: gratuito per uso non commerciale, funziona su github.io, non usa cookie e non richiede il banner GDPR. Crea un account (scegli tu il codice) e incolla prima di `</body>` in `index.html`, `settimanale/index.html` e `en/settimanale/index.html`:

```html
<script data-goatcounter="https://IL-TUO-CODICE.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
```

Non l'ho inserito io: serve un tuo account, e pubblicarlo è una tua scelta.

## Revisione: domenica 3 gennaio 2027

Ci saranno stati quattro Settimanali (6, 13, 20 e 27 dicembre). **Tieni il Settimanale se almeno una di queste è vera:**
- almeno **25 visite** al numero nella settimana dopo l'uscita (GoatCounter), escluse le tue;
- almeno **una reazione** di qualcuno che non sei tu: una risposta, una condivisione, un «l'ho letto»;
- l'hai **letto per intero tu stesso** in almeno 3 domeniche su 4, e ti è servito.

**Se nessuna è vera**, secondo i tuoi stessi criteri anche il Settimanale è riempitivo. Fermalo, tieni l'archivio come portfolio di design e AI craft, e scrivi un post su cosa hai imparato. È un buon modo di chiudere un esperimento, non un fallimento.

**Riattiva il Quotidiano solo se** almeno 3 persone lo chiedono senza che tu glielo suggerisca, oppure se GoatCounter mostra che le pagine dell'archivio del Quotidiano ricevono più visite del Settimanale.

## Da dove vengono i numeri

- Archivi: `quotidiano/data/issues.json`, `en/quotidiano/data/issues.json`, `settimanale/data/issues.json`, `en/settimanale/data/issues.json`. Per un report completo: `python3 decisione/audit.py` (vedi sotto).
- Reuters Institute, *Digital News Report 2025*; Nieman Lab, ottobre 2025.
- MailerLite, *Email cadence and frequency best practices*; Danny Brown, 10/12/2014; HubSpot, riorganizzazione delle iscrizioni email del blog.
- GoatCounter: goatcounter.com.

## Lo script di audit

`decisione/audit.py` legge i quattro archivi e stampa un report in Markdown: volumi, buchi nel calendario, copertura inglese, foto e poster di ripiego, parole per edizione, fonti ripetute nel Quotidiano, quante fonti del Settimanale sono già nel Quotidiano della stessa settimana, quali strati editoriali ha ogni numero e quali file del sito dipendono dai dati del Quotidiano. Usa solo la libreria standard.

```sh
python3 decisione/audit.py > decisione/AUDIT.md
```

Le cifre di questo memo le ho contate a mano dagli stessi file. Lo script non l'ho potuto eseguire: lanciarlo serve anche a controllare il memo.

## Verifica (4 dicembre 2026)

Lo script è stato eseguito sugli archivi al 4 dicembre ([AUDIT.md](decisione/AUDIT.md)). Le cifre del memo tornano, con una precisazione:

- 26 + 13 edizioni del Quotidiano, 4 + 4 Settimanali, 39 su 47 (83%): confermato.
- 11 poster generati nelle ultime 12 edizioni italiane: confermato (l'unica foto è quella del 4 dicembre).
- 4 giorni mancanti dal 27 al 30 novembre: confermato, ed è l'unico buco.
- **Edizione inglese, «13 giorni su 26»: vero ma fuorviante.** L'inglese è partito il 17 novembre e per scelta non ha recuperato le edizioni precedenti: da allora copre 13 giorni su 14 (manca solo il 18 novembre).
- Notizie ripetute: confermato per Huang e per Gemini 4 Live (3 e 4 dicembre). A livello di link le ripetizioni sono rare (6 link su 405), ma tra i titoli d'apertura di giorni consecutivi lo script trova 18 coppie che sembrano la stessa notizia (alcune sono falsi positivi): il fenomeno è più ampio di quanto dica il memo.
- In più: dal secondo numero, il 100% delle fonti del Settimanale era già nel Quotidiano della stessa settimana. È il motivo per cui la nota di Carlo è lo strato che manca.

Le cifre esterne (Reuters Institute, MailerLite, Danny Brown, HubSpot) non sono state ricontrollate.
