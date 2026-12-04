# Stop the Daily, keep the Weekly

*Decision memo · 4 December 2026 · Italiano: [MEMO.md](MEMO.md)*

## Recommendation

**Stop the Daily (Italian and English) from Sunday 6 December 2026. Keep the Weekly and add a short note of your own to it. Freeze the Daily's archive without deleting it. On 3 January 2027 look at the numbers and decide whether the Weekly deserves to continue.**

The decision can be undone: to bring the Daily back, just switch the scheduled task on again.

## Why

**1. The Daily adds no text.** The About page says so plainly: "the text is the newsletter's" (`chi-siamo/index.html:83`). The Daily lays out PierG's *Daily Brief* again, which its subscribers already get by email. It is not invented slop, it is a faithful duplicate. Anyone who wants that news already has the original.

**2. It is almost all the work and almost none of the ideas.** In a month there were 26 Italian and 13 English editions of the Daily, against 4 + 4 issues of the Weekly. The Daily is **83% of what comes out** (39 of 47). The editorial work is all in the Weekly: choosing the themes, writing the cover and the longer pieces, the comment and "Another reading", which challenges its argument.

**3. The Daily runs on its own, and it shows.** From the archives:
- in 11 of the last 12 Italian editions the lead image is the fallback generated poster, not a photo. The poster appears when `scripts/foto.py` finds nothing, and nobody chooses;
- 4 days are missing, from 27 to 30 November;
- the English edition covers 13 days out of 26;
- the same stories come back day after day: Jensen Huang and the chips that ended up in China are in both the 3 and the 4 December editions, and so is Gemini 4 Live.

That is what you describe: something done because it is easy.

**4. Readers trust AI without people less.** Reuters Institute, *Digital News Report* 2025: only 12% are comfortable with news made entirely by AI. That rises to 43% for news made by people with AI help and 62% for news made only by journalists. The Daily, with 0–5 minutes of your time a day, sits in the 12% band. A Weekly with a visible choice of yours moves towards the 43% band.

**5. Publishing less often usually does no harm.** In the MailerLite benchmark daily senders average a 30.0% open rate, weekly senders 33.2%. Danny Brown moved to a single Sunday newsletter and gained 3–4 points of opens. HubSpot merged its daily and weekly emails into one subscription. These are anecdotes, but none shows harm.

**6. It matches what you said.** You want "real readers, personal usefulness, showcasing design and AI craft". Today the Daily gives you none of the three: no measurable readers, you read it little yourself, and the 26 editions already made are enough to show the design. The Weekly is where you say there is "a bit of curation". Stopping the Daily leaves you, in your words, "focusing on what matters".

## What is lost

Little, and it can be recovered:
- **the poster design** (a colour per day, the lead photo): it stays visible in the frozen archive, which becomes the portfolio;
- **the Weekly's "in the Daily →" links**: they still work for issues up to 29 November. In new issues they disappear on their own, because the Weekly treats the Daily as optional (`settimanale/index.html`, comment "il Quotidiano è facoltativo");
- **the daily habit** as an experiment: you have done it, and you said it taught you something.

## Closing checklist (about 30 minutes)

1. **Switch off Claude's scheduled task** that adds the edition every morning (README, line 18), for Italian and English. It is the only essential step and it lives outside the repo.
2. **Do not delete** `quotidiano/`, `en/quotidiano/` or `quotidiano/feed.xml`: the home page (`assets/home.js:24`) and the Weekly read that data. Frozen, they do not break.
3. At the top of `quotidiano/index.html` and `en/quotidiano/index.html` add a line: *"The Daily came out from 5 November to 4 December 2026 and is now an archive. The day's news is in PierG's Daily Brief; on Sundays there is the Weekly."*
4. In `chi-siamo/index.html:83` and `:97` (and the matching lines of `en/chi-siamo/`) change "Every morning" to "Archive, Nov–Dec 2026". Do the same with `og:description` in `index.html:10` and `en/index.html:10` and with the Daily's card on the home page.
5. In `assets/home.js:30` the label "Today's lead story" would become false: change it to "The last edition".
6. Add a last item to the Daily's RSS feed pointing to the Weekly, so subscribers find it.
7. Weekly: under the cover add **"Carlo's note"**, 2–3 lines of your own: why this theme, what you think of it, what you would leave out. Ten minutes a week, and it is the human layer that is missing today.

## How to measure (before deciding again)

Today "nobody reads it" is an impression: the site has no statistics. Add **GoatCounter**: free for non-commercial use, works on github.io, uses no cookies and needs no GDPR banner. Create an account (you choose the code) and paste before `</body>` in `index.html`, `settimanale/index.html` and `en/settimanale/index.html`:

```html
<script data-goatcounter="https://YOUR-CODE.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
```

I did not add it: it needs your account, and publishing it is your choice.

## Review: Sunday 3 January 2027

There will have been four Weeklies (6, 13, 20 and 27 December). **Keep the Weekly if at least one of these is true:**
- at least **25 visits** to the issue in the week after it comes out (GoatCounter), not counting yours;
- at least **one reaction** from someone who is not you: a reply, a share, an "I read it";
- you **read it in full yourself** on at least 3 Sundays out of 4, and it was useful.

**If none is true**, by your own criteria the Weekly is filler too. Stop it, keep the archive as a portfolio of design and AI craft, and write a post on what you learned. It is a good way to close an experiment, not a failure.

**Bring the Daily back only if** at least 3 people ask for it without you prompting them, or GoatCounter shows that the Daily's archive pages get more visits than the Weekly.

## Where the numbers come from

- Archives: `quotidiano/data/issues.json`, `en/quotidiano/data/issues.json`, `settimanale/data/issues.json`, `en/settimanale/data/issues.json`. For a full report: `python3 decisione/audit.py` (see below).
- Reuters Institute, *Digital News Report 2025*; Nieman Lab, October 2025.
- MailerLite, *Email cadence and frequency best practices*; Danny Brown, 10/12/2014; HubSpot, reorganisation of the blog's email subscriptions.
- GoatCounter: goatcounter.com.

## The audit script

`decisione/audit.py` reads the four archives and prints a Markdown report (in Italian): volumes, calendar gaps, English coverage, photos and fallback posters, words per edition, repeated sources in the Daily, how many of the Weekly's sources were already in the same week's Daily, which editorial layers each issue has and which site files depend on the Daily's data. Standard library only.

```sh
python3 decisione/audit.py > decisione/AUDIT.md
```

## Check (4 December 2026)

The script was run on the archives as of 4 December ([AUDIT.md](decisione/AUDIT.md)). The memo's figures hold, with one caveat:

- 26 + 13 Daily editions, 4 + 4 Weeklies, 39 of 47 (83%): confirmed.
- 11 generated posters in the last 12 Italian editions: confirmed (the only photo is 4 December's).
- 4 missing days, 27 to 30 November: confirmed, and it is the only gap.
- **English edition, "13 days out of 26": true but misleading.** English started on 17 November and by choice did not backfill earlier editions: since then it covers 13 days out of 14 (only 18 November is missing).
- Repeated stories: confirmed for Huang and Gemini 4 Live (3 and 4 December). Repeated links are rare (6 of 405), but among the headlines of consecutive days the script finds 18 pairs that look like the same story (a few are false positives): it happens more often than the memo says.
- Also: from the second issue on, 100% of the Weekly's sources were already in the same week's Daily. That is why Carlo's note is the missing layer.

The external figures (Reuters Institute, MailerLite, Danny Brown, HubSpot) were not rechecked.
