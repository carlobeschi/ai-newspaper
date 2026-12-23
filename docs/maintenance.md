# Guida tecnica

[Torna al README](../README.md)

I percorsi e i comandi partono dalla radice del repository.

## Struttura

| Percorso | Cosa contiene |
|---|---|
| `index.html` | Pagina d'ingresso con i link ai giornali |
| `quotidiano/` | **Il Quotidiano dell'AI**: `index.html`, `data/issues.json` (edizioni, la più recente per prima), `img/<data>.webp` (foto di apertura) |
| `settimanale/` | **Il Settimanale dell'AI**: `index.html`, `data/issues.json` (numeri, il più recente per primo), `img/<data>-<pezzo>.webp` |
| `scripts/foto.py` | Immagine d'apertura: foto con licenza libera da Wikimedia Commons, poi Pexels (se c'è `PEXELS_API_KEY`), poi un poster generato nel colore del giorno. Le regole per la routine sono in `scripts/FOTO.md`, insieme alle linee guida Better Images of AI per foto, poster e prompt Midjourney |
| `scripts/feeds.py` | Genera i feed RSS `quotidiano/feed.xml`, `settimanale/feed.xml` e le versioni inglesi `en/quotidiano/feed.xml`, `en/settimanale/feed.xml` (lo lancia la GitHub Action `feeds.yml` a ogni nuova edizione) |
| `scripts/check.py` | Controlla i quattro `data/issues.json`: JSON valido, campi obbligatori, date uniche e dalla più recente, immagini esistenti, numeri del Settimanale presenti in entrambe le lingue (lo lancia la GitHub Action `check.yml`) |
| `scripts/check_parser.py` | Controlla con node che `feeds.py` e `quotidiano/index.html` leggano il markdown delle edizioni allo stesso modo (lo lancia `check.yml`) |
| `scripts/en_settimanale.py` | Costruisce `en/settimanale/index.html` da `settimanale/index.html`: si modifica solo la pagina italiana, poi si lancia lo script (`check.yml` controlla che siano allineate) |
| `scripts/pagine.py` | Scrive `settimanale/numero/<data>/` (e la versione inglese): una pagina statica per numero, con titolo e copertina per le anteprime dei link. La lancia `feeds.yml` |
| `*/img/og.png`, `og.png` | Immagini di anteprima per i link condivisi (WhatsApp, social) |

## Immagini e attribuzione

La [guida alle immagini](../scripts/FOTO.md) descrive la scelta delle fonti, i crediti e le indicazioni per le illustrazioni. Per una fotografia conserva autore, licenza e pagina di origine insieme al file, alla descrizione accessibile e alla didascalia.

## Flusso editoriale

Il Quotidiano (italiano e inglese) è uscito dal 5 novembre al 4 dicembre 2026 ed è ora un archivio congelato: l'attività pianificata che aggiungeva un'edizione ogni mattina è disattivata (per riattivarlo basta riaccenderla). I dati in `quotidiano/` e `en/quotidiano/` restano: la home e il Settimanale li leggono. Vedi [MEMO.md](../MEMO.md).

Ogni domenica un'attività pianificata di Claude scrive il nuovo numero del Settimanale (italiano e inglese) a partire dalle newsletter della settimana e fa commit su `main`. Il campo facoltativo `note` = `{"body": ["paragrafo", ...]}` è «La nota di Carlo» sotto la copertina: la scrive Carlo, mai Claude. Per il numero di domenica Carlo può scriverla in `settimanale/nota.md`, che la routine copia nel numero e poi svuota.

## Pubblicazione e automazione

GitHub Pages pubblica il sito dalla radice di `main`.

Prima di ogni commit dei dati lanciare `python3 scripts/check.py` e `python3 scripts/pagine.py`: se segnala problemi, correggerli prima di pubblicare.

Per eseguire gli stessi controlli del [workflow di verifica](../.github/workflows/check.yml) servono Python 3 e Node.js.

```sh
python3 scripts/check.py
python3 scripts/check_parser.py
python3 scripts/en_settimanale.py --check
```

## Formato dei dati

Esempio di un’edizione del Quotidiano

```json
{"date": "YYYY-MM-DD", "markdown": "...", "photo": {"file": "img/YYYY-MM-DD.webp", "author": "...", "license": "...", "source": "Wikimedia Commons", "page": "...", "alt": "...", "caption": "Immagine di repertorio: ..."}}
```

Il [Settimanale](../settimanale/data/issues.json) usa campi distinti per copertina (`cover`), approfondimenti (`features`), commento (`opinion`) e brevi (`brief`). Sotto il commento, il campo facoltativo `opinion.counter` = `{"title": "...", "body": ["paragrafo", ...]}` diventa il riquadro «Un'altra lettura»: l'obiezione più forte alla tesi del commento. Nelle brevi la testata viene ricavata dall'url; per forzarla, aggiungere `"source": "Nome testata"`.

I due giornali si leggono a vicenda: il Quotidiano segnala le notizie riprese dal Settimanale, il Settimanale rimanda alle notizie del Quotidiano da cui nasce (confrontando gli url delle fonti).

## Anteprima locale

```sh
python3 -m http.server 8000
# http://localhost:8000/quotidiano/
# http://localhost:8000/settimanale/
```
