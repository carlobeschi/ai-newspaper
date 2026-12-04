# Immagine d'apertura del Quotidiano

Regole per la routine giornaliera (passo "foto"). La storia d'apertura è il primo titolo in **grassetto** della prima sezione "## ".

## Linee guida per tutte le immagini (Better Images of AI)

Valgono per foto, poster generati e prompt Midjourney, sul Quotidiano e sul Settimanale. Fonte: *Better Images of AI: A Guide for Users and Creators* (Dihal e Duarte, 2023, betterimagesofai.org). Prima di scegliere o descrivere un'immagine controlla i quattro criteri:

- **Onestà**: mostra quello che la tecnologia fa davvero oggi, niente di più. Niente futuri improbabili (un'AI medica non è un robot con lo stetoscopio).
- **Umanità**: l'AI la fanno e la usano persone. Mostra persone al lavoro con la tecnologia (sviluppatori, chi etichetta i dati, operai, medici, insegnanti, utenti), di età, genere e origini diverse, non l'AI come una persona.
- **Necessità**: illustra il tema vero della notizia. Una storia sull'AI in agricoltura vuole campi e trattori, una sull'energia vuole centrali e tralicci, una sul lavoro vuole uffici e persone. Non serve "disegnare l'AI" ogni volta.
- **Specificità**: scegli l'oggetto concreto di cui si parla (un chip, un data center, un call center, una telecamera di riconoscimento facciale, un modulo, un'aula di tribunale, una miniera di terre rare), non un'"AI" generica.

Da evitare sempre (foto, query, scene Midjourney):
- robot umanoidi, androidi pensosi, robot bianchi, mani robotiche, il Terminator e ogni riferimento di fantascienza (astronavi, ologrammi, Matrix, 2001, Minority Report);
- cervelli (luminosi, di circuiti, di neuroni), reti di nodi che "pensano", volti metà umani metà circuito;
- codice che piove, muri di 0 e 1, schermi pieni di simboli incomprensibili;
- la *Creazione di Adamo* con la mano del robot e ogni immagine "mistica" o divina dell'AI;
- uomini bianchi in giacca e cravatta come simbolo di chi comanda l'AI;
- il blu "tecnologico": bagliori, neon, glow e luci da fantascienza. Nel giorno blu del sito il blu resta un inchiostro piatto da stampa, mai luminoso.

Da preferire: luoghi reali e il loro impatto (data center visti da fuori nel paesaggio, linee elettriche, acqua di raffreddamento, miniere, magazzini), persone comuni e lavoratori in contesti reali, oggetti quotidiani (telefoni, documenti, badge, telecamere, schermi di un ufficio), l'effetto sulla società (una fila, un'aula, un ospedale, un campo, un'urna). Nelle query in inglese usa parole come "workers", "office", "factory", "farm", "hospital", "classroom", "power lines", "server room", "chip factory", "warehouse", mai "artificial intelligence", "AI", "robot" o "brain" da sole.

Prompt Midjourney: lo stile della casa resta lo stesso (bicromia inchiostro #16171b + colore del giorno su carta #f4f1e8, retino a mezzatinta, aspetto da manifesto, `--style raw --v 7`, niente testo, apertura del Quotidiano in `--ar 4:5`). Cambia la scena: persone anonime e diverse (nessuna persona reale riconoscibile) e oggetti o luoghi concreti della notizia. Aggiungi sempre in coda `--no text, letters, words, robot, android, humanoid, cyborg, brain, glowing, neon, hologram, binary code, matrix, circuit face, logos`.

Esempio di scena giusta, per una notizia sugli agenti AI in ufficio: `a customer service worker at a desk reviewing a long checklist on a laptop while a printer outputs forms`. Sbagliata: `robotic hands typing on a keyboard`.

### Fonte: la libreria Better Images of AI

La libreria https://betterimagesofai.org/images raccoglie immagini sull'AI fatte da artisti secondo queste linee guida, gratuite con licenza **CC BY 4.0** (controlla comunque la licenza sulla scheda di ogni immagine). Si usa in due modi:

1. **Come immagine d'apertura o del Settimanale**, quando una sua immagine racconta bene la notizia (temi ricorrenti: lavoro e automazione, dati e sorveglianza, "AI slop", ambiente, corsa all'AI). Dal cloud il sito è bloccato dal proxy, quindi lo script non la scarica da solo: la usiamo quando Carlo manda il link di un'immagine o quando la si può scaricare (agente web-fetch o browser). Salvala come `quotidiano/img/<data>.webp` (o `settimanale/img/<D>-<id>.jpg`) e scrivi `photo` così, senza `illustration`, in modo che il sito la stampi in bicromia come le foto:

   ```json
   {"file": "img/<data>.webp", "author": "<Artista [& partner]>", "license": "CC BY 4.0",
    "source": "Better Images of AI", "page": "<link alla scheda dell'immagine, oppure https://betterimagesofai.org/images>",
    "alt": "<cosa si vede, in italiano>",
    "caption": "Immagine di repertorio: <descrizione>. Adattata in bicromia dal Quotidiano dell'AI."}
   ```

   La didascalia diventa "Foto: Artista / Better Images of AI · CC BY 4.0", con il link alla scheda e alla licenza: è l'attribuzione che chiede la libreria (*Artista / https://betterimagesofai.org / https://creativecommons.org/licenses/by/4.0/*). La frase "Adattata in bicromia" segnala la modifica, obbligatoria per la licenza. Copia nome dell'artista e titolo esattamente dalla scheda. Edizione inglese: `caption` "Stock image: <...>. Adapted into two colours by The AI Daily." (Settimanale inglese: "...by AI Weekly.").
2. **Come ispirazione per i prompt Midjourney**: guarda come la libreria mostra un tema (per esempio contadine in un campo con radici che diventano reti, una segretaria tra agende e finestre di gestionali, operai sotto icone di profilazione) e riprendi l'idea della scena, non lo stile né l'immagine. Mai copiare o citare nel prompt un'opera o un artista della libreria.

1. **Midjourney di Carlo** vince sempre: se Carlo ha mandato un'illustrazione per quella data, usa quella (vedi `photo.illustration`).
2. Scegli 2-3 query brevi in inglese su un soggetto specifico e reale della notizia, seguendo le linee guida qui sopra (un luogo, un edificio, un oggetto, un settore, persone al lavoro: "data center", "New York Stock Exchange", "GPU chip", "call center workers"; niente ritratti di privati né loghi, niente robot, cervelli o codice). Dalla radice del repo:

   ```
   python3 -I scripts/foto.py quotidiano <data> "<query1>" "<query2>"
   ```

   Lo script prova, in ordine:
   - **Wikimedia Commons** (solo licenze libere). L'IP del cloud è condiviso e Wikimedia risponde spesso 429: lo script rispetta `Retry-After` e aspetta fino a ~4 minuti. Con la variabile `WIKIMEDIA_TOKEN` le richieste sono autenticate.
   - **Pexels**, solo se è impostata `PEXELS_API_KEY` (servono anche i domini `api.pexels.com` e `images.pexels.com` nella rete dell'ambiente).
   - **Poster generato**: composizione astratta in bicromia (inchiostro + colore del giorno), retino a mezzatinta, 4:5. Non serve rete. Ci sono 8 composizioni (disco, sole, diagonali, griglia, registro, onde, triangoli, colonne) che ruotano con la data, quindi due giorni di fila non si somigliano.

   Salva `quotidiano/img/<data>.webp` e stampa il JSON da mettere in `photo`.
3. Guarda l'immagine scaricata (Read). Se è una foto che non c'entra, è fuorviante o cade in uno dei cliché da evitare (robot, cervelli, codice, blu fantascienza), cancellala e riprova con altre query o usa il poster.
4. Campo `photo`:
   - **Foto** (`source` "Wikimedia Commons" o "Pexels"): sostituisci `alt` con una breve descrizione italiana di ciò che si vede e aggiungi `caption` = "Immagine di repertorio: ..." (mai dire che mostra l'evento).
   - **Poster generato** (`"generated": true`): tieni il JSON così com'è (`illustration`, `alt` già descrittivo, `credit`). Niente `caption`: sotto l'immagine compare solo "Grafica generata dal Quotidiano dell'AI."
5. Edizione inglese (`en/quotidiano/data/issues.json`), se la routine la aggiorna: stessa immagine con `file` = `../../quotidiano/img/<data>.webp` e testi tradotti; per il poster niente `caption`, `alt` tradotto, `credit` "Graphic generated by The AI Daily.", `author` "Graphic generated by The AI Daily", `source` "The AI Daily".
