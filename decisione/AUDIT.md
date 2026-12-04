# Audit degli archivi

Generato da `python3 decisione/audit.py`. Le date del Quotidiano sono i giorni di ricezione della newsletter.

## 1. Volumi

| Archivio | Edizioni | Dal | Al |
|---|---|---|---|
| Quotidiano (it) | 26 | 2026-11-05 | 2026-12-04 |
| Quotidiano (en) | 13 | 2026-11-17 | 2026-12-04 |
| Settimanale (it) | 4 | 2026-11-08 | 2026-11-29 |
| Settimanale (en) | 4 | 2026-11-08 | 2026-11-29 |

Il Quotidiano è **39 su 47** uscite (83%).

## 2. Buchi nel calendario del Quotidiano italiano

- 2026-11-27 → 2026-11-30 (4 giorni)

Totale giorni mancanti: **4** su 30.

## 3. Copertura dell'edizione inglese

- Edizioni inglesi: **13** su 26 italiane in tutto; dal 2026-11-17 (inizio dell'inglese): 13 su 14.
- Giorni italiani senza inglese dopo il 2026-11-17: 2026-11-18

## 4. Immagine d'apertura del Quotidiano italiano

- foto (Wikimedia Commons): 14
- poster generato: 11
- illustrazione (Midjourney): 1

Ultime 12 edizioni: **11** con poster generato di ripiego.

| Data | Apertura |
|---|---|
| 2026-12-04 | foto (Wikimedia Commons) |
| 2026-12-03 | poster generato |
| 2026-12-02 | poster generato |
| 2026-12-01 | poster generato |
| 2026-11-26 | poster generato |
| 2026-11-25 | poster generato |
| 2026-11-24 | poster generato |
| 2026-11-23 | poster generato |
| 2026-11-22 | poster generato |
| 2026-11-21 | poster generato |
| 2026-11-20 | poster generato |
| 2026-11-19 | poster generato |

## 5. Parole per edizione

- Quotidiano (it): media 1347, min 744, max 1672
- Quotidiano (en): media 1302, min 686, max 1568
- Settimanale (it): media 5778, min 5611, max 6053
- Settimanale (en): media 5484, min 5302, max 5806

(Per il Settimanale si contano tutte le parole del JSON del numero, chiavi comprese: è una stima per eccesso.)

## 6. Ripetizioni nel Quotidiano italiano

- Link distinti: 405; usati in più di un'edizione: **6** (1%).
- Di questi, ripresi in due edizioni di giorni consecutivi: **2**.

  - 2026-11-22, 2026-11-23: https://twitter.com/tesla/status/2124222447855743019
  - 2026-11-13, 2026-11-14: https://wiseup.readwise.io/wiseup-vol-93-sedaris-sanderson-and-goodreads-cross-posting-2

Coppie di edizioni consecutive che condividono almeno un link:

- 2026-11-13 e 2026-11-14: 1 link in comune
- 2026-11-22 e 2026-11-23: 1 link in comune

Totale: 2 coppie.

Probabile stessa notizia in edizioni consecutive (titoli delle sezioni principali con almeno due nomi propri o cifre in comune; euristica, qualche falso positivo):

- 2026-11-06 «OpenAI punta all'IPO nel 2027 trainata dai ricavi enterprise» / 2026-11-07 «OpenAI raccoglie 11 miliardi ma abbassa il target, mentre le stime sull'IPO di Anthropic calano a 1,1 trilioni»
- 2026-11-10 «Meta presenta Muse Ember, modello specializzato per l'esecuzione di agenti» / 2026-11-11 «Meta presenta Muse Ember, modello efficiente ottimizzato per carichi agentici»
- 2026-11-11 «Anthropic fissa i termini dell'IPO con valutazione fino a 1.400 miliardi» / 2026-11-12 «Anthropic illustra la strategia multi-chip e i moltiplicatori di calcolo nel roadshow dell'IPO»
- 2026-11-12 «Il consiglio di Nvidia valuta l'uscita di Jensen Huang dopo un secondo scandalo interno» / 2026-11-13 «Jensen Huang si dimette da Nvidia tra indagini e rischi di concentrazione»
- 2026-11-12 «Google lancia Gemini Decision 1 per gestire decisioni agentiche multimodali a basso costo» / 2026-11-13 «Google lancia Gemini 4 Hydrogen, ottimizzato per l'esecuzione rapida di agenti»
- 2026-11-13 «Jensen Huang si dimette da Nvidia tra indagini e rischi di concentrazione» / 2026-11-14 «Huang lascia Nvidia tra lo scandalo e l'uso di chip Blackwell vietati in Cina»
- 2026-11-18 «GPT-6.2 Astra e Sol: OpenAI rinnova la frontiera con forti tagli di prezzo» / 2026-11-19 «OpenAI lancia GPT-6.2 Astra e Sol tagliando i costi di calcolo fino al 60%»
- 2026-11-18 «Anthropic IPO: Amazon e Google controlleranno quasi il 30% del capitale azionario» / 2026-11-19 «Anthropic fissa il prezzo dell'IPO a 83 dollari con una valutazione di 1.500 miliardi»
- 2026-11-19 «Anthropic fissa il prezzo dell'IPO a 83 dollari con una valutazione di 1.500 miliardi» / 2026-11-20 «Anthropic debutta al Nasdaq a 1.500 miliardi di dollari nella più grande IPO tech»
- 2026-11-19 «OpenAI lancia GPT-6.2 Astra e Sol tagliando i costi di calcolo fino al 60%» / 2026-11-20 «OpenAI pubblica il system card di GPT-6.2: Astra tace sugli ostacoli nel 22% dei casi»
- 2026-11-20 «Google DeepMind lancia Gemini 4 Neon: frontiera efficiente per coding e flussi agentici» / 2026-11-21 «Google porta Computer Use in Gemini per Mac per eseguire task sul desktop»
- 2026-11-24 «Nvidia reintegra Jensen Huang dopo il veto del cda e l'intervento della Casa Bianca» / 2026-11-25 «Jensen Huang rientra in Nvidia: Washington e i mercati impongono il passo»
- 2026-11-24 «Amazon compra Decart per 7,5 miliardi per spingere i chip Trainium» / 2026-11-25 «Amazon rileva la tecnologia di Decart per 7,5 miliardi di dollari»
- 2026-11-24 «Lean certifica la dimostrazione dell'ipotesi di Riemann assistita da Claude» / 2026-11-25 «La prova Lean dell'ipotesi di Riemann disorienta i matematici»
- 2026-11-24 «Z.ai rilascia GLM-5.4 con architettura Looped Transformer per il coding» / 2026-11-25 «Z.ai presenta GLM-5.4 con architettura Loop Transformer»
- 2026-12-02 «Amazon rilascia Ergo, modello open-weight da 1,1T per compiti agentici» / 2026-12-03 «Amazon rilascia Ergo, MoE open-weight da 1,1 trilioni di parametri»
- 2026-12-02 «AWS e Anthropic portano Claude on-premises nei data center aziendali» / 2026-12-03 «Anthropic Claude sbarca on-premises nei data center aziendali con AWS»
- 2026-12-03 «Jensen Huang ammette al Congresso il dirottamento di chip verso la Cina» / 2026-12-04 «Jensen Huang ammette falle nella filiera e chip Nvidia contrabbandati in Cina»

Totale: 18 coppie di titoli da controllare a occhio.

## 7. Fonti del Settimanale già nel Quotidiano della stessa settimana

| Numero | Settimana | Fonti | Già nel Quotidiano |
|---|---|---|---|
| 1 | 1–7 novembre 2026 | 44 | 28 (64%) |
| 2 | 8–14 novembre 2026 | 48 | 48 (100%) |
| 3 | 15–21 novembre 2026 | 52 | 52 (100%) |
| 4 | 22–28 novembre 2026 | 36 | 36 (100%) |

## 8. Strati editoriali di ogni numero del Settimanale

| Numero | copertina | approfondimenti | commento | un'altra lettura | copertina illustrata | nota di Carlo |
|---|---|---|---|---|---|---|
| 1 | sì | 3 | sì | sì | sì | no |
| 2 | sì | 3 | sì | sì | sì | no |
| 3 | sì | 3 | sì | sì | sì | no |
| 4 | sì | 3 | sì | sì | sì | no |

## 9. File del sito che leggono i dati del Quotidiano

- `.github/workflows/feeds.yml`: quotidiano/data/issues.json, quotidiano/feed.xml
- `assets/home.js`: quotidiano/data/issues.json
- `chi-siamo/index.html`: quotidiano/feed.xml
- `en/chi-siamo/index.html`: quotidiano/feed.xml
- `en/index.html`: quotidiano/feed.xml
- `en/settimanale/index.html`: DAILY, dailyLink
- `index.html`: quotidiano/feed.xml
- `scripts/feeds.py`: quotidiano/data/issues.json, quotidiano/feed.xml
- `settimanale/index.html`: DAILY, dailyLink, quotidiano/data/issues.json

Per questo `quotidiano/` e `en/quotidiano/` vanno congelati, non cancellati.
