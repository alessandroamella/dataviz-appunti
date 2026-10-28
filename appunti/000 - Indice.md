# Indice — Data Visualization

Mappa del corso. Una riga per lezione, in ordine di programma: link alla nota più
una frase su cosa copre. Le voci senza link non hanno ancora una nota.

## Programma

1. **Introduction** — [[2026-08-24 - Lecture 1]] — cos'è la DataVis, il pipeline dai dati alla vista, perché visualizzare.
2. **Visual Encoding** — [[2026-08-31 - Lecture 2]] — marks e channels, tipi di dato (nominale/ordinale/quantitativo), quali channel reggono quali dati, pre-attentive processing e Gestalt.
3. **Basic Chart Types** — [[2026-09-09 - Lecture 3]] — scatterplot (e overplotting/overcrowding), line chart, area chart e stacked area, bar/column chart, histogram, varianti radiali; più due critiche di visualizzazione registrate.
4. **Interaction** — [[2026-09-14 - Lecture 4]] — mantra di Shneiderman, overview + detail (minimap, zoom & pan, smooth navigation, navigational cues), focus + context e interactive lenses, multiple coordinated views e brushing & linking, tangible interaction; più due critiche dal vivo (Republican primaries, history of pandemics).
5. **Visualization Design** — [[2026-09-21 - Lecture 5]] — data abstraction (context/content, extent, interpolazione IDW, scalar/vector/tensor) e task abstraction (identify/locate, Gotz & Zhou, Andrienko), Design Activity Framework, Five Design Sheet method, design principles, evaluation col nested model di Munzner; più le TA session 4 (30 & 75, esercizi sui colori) e 5 (FdS sul progetto) e due critiche registrate (Displaced People, COVID connected scatterplot).
6. **Data Preprocessing** — [[2026-09-28 - Lecture 6]] — profiling (access modality, plausibilità, placeholder, Benford/Zipf, il problema degli standard), wrangling (imputation vs. amputation, missingness map, de-duplication, uncertainty), transformation (stratified/quota sampling, Douglas–Peucker, aggregation); più il setup del black hat exercise.
7. **Recap 1st Half** — [[2026-10-05 - Lecture 7]] — i tre modelli (nested model = design, pipeline = creazione, van Wijk = uso) e dove ci stanno expressiveness/effectiveness, context/content, lenti, MCV; quiz da 15 domande; ⭐ TA session 7 = simulazione d'esame con voti; TA session 8 = i modelli applicati a Jimmy.
8. **Multivariate DataVis** — [[2026-10-19 - Lecture 8]] — ternary plot, SPLOM, RadViz; parallel coordinates (pattern, riordino, clutter), parallel sets vs. Sankey, radar chart (sconsigliato); trellis display e mosaic plot; glyph (Chernoff faces) e pixel-based (space-filling curve, literature fingerprinting); più le critique 7 (Wireless Signal Map) e 8 (Educational Investment Map).
9. **Temporal DataVis** — [[2026-10-26 - Lecture 9]] — aspetti del tempo (scale, scope, arrangement, granularity) e task temporali, time → space vs. time → time (small multiples vs. animation, Gapminder), horizon graph, calendar, triangular model, Outflow e time map, stack zooming e ChronoLenses; più le critique 9 (religioni USA) e 10 (mappa bivariata del Wisconsin) e lo speed critique.
10. **Geospatial DataVis**

(La seconda metà continua da qui.)

## Da ripassare

<!-- Gli argomenti che non tornano ancora. Togli la riga quando tornano. -->

## Esame

- **Formato:** orale, 20 minuti (slot da 30), con co-censore interno non necessariamente esperto di visualizzazione. Tre parti: pitch del progetto ≤3 min + Q&A (~7 min) · discussione di un argomento del corso (~7 min) · critica di una visualizzazione mai vista, stampata in A3 (~6 min). Dettagli in [[2026-08-24 - Lecture 1]] §14.
- **Date:** sessione regolare 6–15 gennaio; giornata anticipata lunedì 14 dicembre. **Ci si prenota da soli** dal link su BrightSpace — lo scheduling dell'exam office va ignorato. Attenzione all'indirizzo email: è l'unico campo non correggibile dopo. Prenotarsi presto: il co-censore viene assegnato per giornata, quindi una volta fissata la data si può cambiare solo verso un'altra data con lo stesso co-censore o un altro slot dello stesso giorno (TA session 5).
- **Logistica (TA session 7):** collegamento via Zoom al proiettore, niente cavi; **schema di Mackinlay stampato sul tavolo**; la critique è su stampa. Voto unico finale (feedback verbale per parte); a parità decide il co-censor. Esame pubblico per legge. Dettagli e due simulazioni commentate in [[2026-10-05 - Lecture 7#⭐ L'esame — TA session 7 (7/10)]].
- **Come si prende un buon voto:** scelte argomentate con i first principles (mai «visually pleasing»); lavoro visibile (~120 h a testa sul progetto); per ogni topic una struttura da dire in 1–1.5 min; critique: un minuto per pensare → nomina il chart type → expressiveness/effectiveness/efficiency → miglioramenti.
- **Fuori programma:**
- **Detto dal docente:** tutto ciò che viene detto a lezione è materia della parte 2, **compresa la lezione 1 introduttiva**, le recap e i concetti delle TA session (glass slipper ecc.). Il quadro dei tre modelli (Lecture 7) «don't be shocked if I ask for this».
