# Il progetto all'esame — ChessViz

La parte 1 dell'esame: **3 minuti di pitch «sharp», poi circa 4 di domande**. Regole e consigli sono in [[2026-11-30 - Lecture 14#⭐ L'esame — TA session 14 (2/12)]] e [[2026-10-05 - Lecture 7#Cosa ne segue per prepararsi]]. Qui: il pitch, le decisioni da difendere, i punti deboli e come rispondere.

Fonti: il report consegnato, il codice e i JSON dell'app. I numeri sono presi da lì. Le domande previste e le risposte sono **mie**, tranne dove è segnato ⭐ (domanda fatta davvero dal docente in una simulazione o a lezione).

- App: <https://condotierro.github.io/DataVis-Project-Visualization-AU/>
- Gruppo: Alessandro (implementazione, §5 e §6 del report), Dawid (task, related work, discussione del design), Baran (campionamento, preprocessing, l'esperto di scacchi), Gaby (motivazione, requisiti). **Focus del pitch: Compare groups.**

---

## Il progetto in cinque righe

| | |
| --- | --- |
| **Utente** | un giocatore di club (o un coach) che si chiede cosa cambia fra il suo livello e quello sopra |
| **Dati** | 100 000 partite Lichess, rated 3+0 blitz, settembre 2026, differenza di Elo ≤ 100; campionamento **proporzionale** in strati da 100 punti |
| **Task** | T1 correlate (risultato × rating) · T2 compare & rank (opening) · T3 locate (dove sulla scacchiera) · T4 characterize distribution (come finisce) · **T5 compare due sottoinsiemi** |
| **App** | un tab per task; un brush globale sul rating filtra tutto, tranne Compare groups che ha i propri selettori |
| **Insight** | la Caro-Kann «da imparare più avanti» a 1000–1399 rende al nero almeno quanto qualsiasi altra famiglia (49.1%, 95% CI 45.4–52.8) |

---

## Il pitch (3 minuti, circa 380 parole)

Da provare con il timer. Prima il problema, poi le **decisioni**, con l'app aperta: i risultati servono solo a mostrare che la decisione ha funzionato.

> **[0:00 — Context, 40 s]** "ChessViz is for club players who want to know what separates them from stronger players. Lichess publishes every game, but existing tools show one position or one player at a time, never two populations side by side. We took 100,000 blitz games from September 2026, sampled proportionally over rating, and built one view per task: who wins, which openings work, where on the board things happen, how games end, and how two groups differ. A brush on the rating histogram filters the first four."
>
> **[0:40 — My part, 100 s]** "I built the web app, and I want to focus on the last view, Compare groups. We added it after our November presentation, where the feedback was that the visualization was too simple. The task is a synoptic comparison of two subsets, which the user defines by rating and opening.
> *[demo: A = 1000–1399 Caro-Kann, B = 1800–2199 Caro-Kann]*
> First decision: the groups have very different sizes, so everything is a share of the group, never a count. Second: to compare two heatmaps you'd have to remember one while reading the other. So the two boards share one color scale, and a third board encodes the difference explicitly, on a diverging scale because zero has a meaning. I use the chessboard itself as the layout because the square is the data's context, and players already know how to read it. Third: orange is always group A and blue always group B, in every chart. And for piece survival, each piece is filled up to how often it's still there at the end, with the number underneath, because the fill alone can't be read precisely."
>
> **[2:20 — Insight and limits, 40 s]** "What do you learn? With the Caro-Kann, results are almost the same in the two groups, but 29% of the lower-rated players never castle, against 18%. If I switch both groups to all openings, that gap stays, so it seems to come from rating, not from the opening. The main limitation is that we haven't tested it with users outside the group, so I can argue that the encoding is right, but not yet that it helps players improve."

**Perché chiudere con il limite?** Perché la domanda sulla evaluation arriva comunque. Detta da te è consapevolezza, chiesta da lui è una lacuna.

---

## Compare groups: le decisioni e l'alternativa scartata

![[project-compare-board.png]]
*Caro-Kann: quota di mosse per casa in A (1000–1399) e B (1800–2199), e la differenza. Arancione = di più in A, blu = di più in B.*

| Decisione | Alternativa scartata | Perché (first principle) |
| --- | --- | --- |
| **Quote**, non conteggi | conteggi assoluti | 696 partite contro 2302: coi conteggi si vedrebbe solo che B è più grande. È la normalizzazione delle mappe ([[2026-10-26 - Lecture 9#⭐ Il catalogo dei problemi (dalla lavagna)]]) |
| **Differenza esplicita** nella terza board | solo due heatmap affiancate | *explicit encoding* invece di affidarsi alla memoria (Gleicher 2018); la juxtaposition da sola obbliga a saltare con gli occhi 64 volte |
| **Stessa color scale** per A e B | una scala per board | stesso colore = stessa quota, altrimenti il confronto è falso: **expressiveness** |
| Scala **diverging** per la differenza | sequential | c'è uno zero con un significato ([[2026-08-31 - Lecture 2#Diverging color scale]]) |
| La scacchiera come layout | bar chart di 64 case | la casa è il **data context** (dove), la quota è il **content**: la position è già occupata dal dove, quindi il quanto va sul color |
| **Square-root** color scale | lineare | poche case centrali (d4, e4, d5, e5) schiaccerebbero le altre. Si cede un po' di expressiveness per effectiveness, come nella heatmap della polio |
| Dot plot con i due gruppi sulla stessa riga | grouped bar | position su scala comune, e la **distanza** fra i punti è la differenza |
| Arancione / blu per A / B | rosso / verde | hue = identity channel per una variabile categorical; coppia colorblind-safe |

![[project-survival.png]]
*Piece survival, gruppo A. Ogni pezzo è riempito dal basso fino alla percentuale di partite in cui è ancora in gioco alla fine; il numero è scritto sotto. Idioma di van Dijk (2022).*

---

## I punti deboli, e come rispondere

Il docente **toglie l'argomento e guarda cosa resta**. Per ognuno: ammettere quello che è vero, dire il motivo, dire il miglioramento.

### ⭐ «How do you know it works? Did you test it with users?»

> "Not with anyone outside the group. Baran plays on Lichess, so he acted as our domain expert, and the only outside feedback was from the course presentation. In terms of the nested model, we can justify the encoding with principles and with the images themselves, but the domain and abstraction levels aren't validated. I'd start with five to eight club players at different ratings, give them tasks such as 'find the opening that works best at your level', and measure whether they answer correctly. Then I'd leave it with them for a few weeks, to see if they come back."

Livelli e metodi in [[2026-09-21 - Lecture 5#Evaluation: il nested model di Munzner]].

### Il riempimento dei pezzi non mente? (lie factor)

Sì, un po', ed è l'attacco più tecnico a Compare groups. Il riempimento taglia il pezzo in **altezza**, ma l'occhio vede l'**area**, e i pezzi hanno la base larga: riempire metà altezza non riempie metà area.

> "You're right: height encodes the value, but people may read the area, and a piece is wider at the base. That's why the exact number is under every piece: the fill is for spotting which pieces stand out, the number is for reading. If precision were the main task I'd use a dot plot; the detail chart of the selected piece already shows survival as a line over rating."

### Survival e lunghezza delle partite (confounding)

Le partite di A sono più corte (31.2 mosse contro 37.5): **meno mosse, meno catture, più pezzi vivi**. Quindi «i giocatori più deboli conservano di più i pezzi» non segue dal grafico.

> "Survival at the end of the game mixes two things, playing style and game length. The chart is correct, but the causal reading isn't. I'd add survival up to a fixed move, for example move 20."

⚠️ Il video dice che i giocatori più deboli «hold on to their queen more»: è proprio questa lettura. Meglio non ripeterla.

### La board della differenza esagera?

La scala si adatta alla differenza **massima** di quel confronto, quindi c'è sempre una casa a colore pieno, anche quando i due gruppi sono quasi uguali. In più è square-root (rende visibili le differenze piccole) e **non ha una legend numerica**, solo «orange: more in A, blue: more in B».

> "Fair point. In the example, the strongest square is c6, 4.0% against 3.3%, so less than one percentage point. The value is on hover, but a legend with numbers, or a fixed scale across comparisons, would be more honest."

### Le barre delle habits non hanno la stessa scala

Ogni habit ha il proprio asse x, perché si mescolano percentuali e numeri di mosse. Quindi 29% e 0.14% hanno barre lunghe quasi uguali.

> "Bars compare A with B within one habit, which is the task. Across habits the length means nothing, so the value is written on every bar. It would be safer to group the percentages on one shared axis."

### ⚠️ Forest plot: «You cut the axis of a bar chart!»

![[project-openings-forest.png]]
*Win rate del nero per famiglia, 1000–1399. L'asse va da 40% a 60%; la linea tratteggiata è la media.*

È la trappola più probabile, perché sembra una bar chart con l'asse tagliato.

> "These aren't bars from zero, they're 95% intervals. The value is encoded by the **position** of the two ends, not by the length, so the axis doesn't need a zero, as in a line chart. The length means uncertainty. The axis is fixed at 40 to 60, so it doesn't jump when you switch side."

Due concessioni pronte: **manca il punto della stima**, e il segno più lungo, quindi più vistoso, è quello *meno* affidabile. Il miglioramento è un punto con una linea sottile. Se chiede perché non uno scatterplot: la prima versione lo era, ma le famiglie con poche partite sembravano le più decisive.

### «You rank by one thing and show another»

L'ordine è per *white wins − black wins*, la barra mostra il win rate della parte scelta. Con molti draw i due ordini possono non coincidere.

> "The order stays fixed when you switch side, so each family keeps its place and you don't lose your mental map. The price is that the bars aren't perfectly sorted."

### L'insight sulla Caro-Kann è solido?

L'intervallo **attraversa la media**, e scegliere la migliore fra 19 famiglie favorisce chi ha avuto fortuna.

> "The data doesn't show that it's better than average. It shows no sign that it's worse, and that's enough to answer 'should I put it off?'. And the interval is what stops me from overclaiming."

### How games end: i grigi sono un magnitude channel?

![[project-endings.png]]
*Checkmate, resignation, draw in tre grigi, time forfeit in blu. Le due stacked bar in alto filtrano il chart in basso.*

L'ending è **categorical**, ma tre valori su quattro stanno su una scala di luminance, che suggerisce un ordine. È lo stesso errore che il docente ha corretto a Rasmus («magnitude channel su dati categorical»).

> "That's a weakness in expressiveness. We wanted one accent to pop out, time forfeit, because clock pressure is specific to blitz, and grey for the rest. But the greys suggest an order that isn't there. I'd use categorical hues of similar luminance."

Nelle stacked bar solo i segmenti alle estremità hanno una baseline comune: per questo checkmate e time forfeit sono messi lì. È una decisione da rivendicare.

### White / grey / black nei risultati

Qui invece la luminance è giusta: il risultato è **ordinal** (1, ½, 0 per il bianco), e i colori sono quelli dei pezzi. Il bianco su sfondo chiaro si perderebbe, da cui il contorno. I draw stanno in mezzo senza baseline, perciò hanno un **line chart** proprio con gli intervalli.

---

## Le altre domande prevedibili

| Domanda | Risposta breve |
| --- | --- |
| ⭐ **How does it scale up?** | "The browser never sees games, only aggregates, so the files grow with the number of bins, not games. A hundred times more games only cost preprocessing, and the intervals get narrower. What doesn't scale is the number of **categories**: 19 families fit in a list, 200 wouldn't, so there's a drill-down. And comparing **more than two groups** would break the difference board." |
| ⭐ **Did you find anything interesting?** | la Caro-Kann; oppure T1: il vantaggio del bianco **non** cresce con il rating. *White − black* passa da 5.0 punti (sotto 1000) a 2.6 (1800–2199) e risale a 3.5 sopra i 2200, mentre i draw vanno dal 2.8% al 7.1% |
| **Why only 3+0, and a gap ≤ 100?** | stessa pressione del tempo in ogni partita; una media Elo sola rappresenta entrambi. *Prezzo:* niente su bullet, rapid e partite sbilanciate |
| **Is it representative?** | proporzionale, quindi rispecchia la popolazione, ma i rating estremi hanno poche partite (2554 sotto 1000) e intervalli larghi. Un **quota sampling** avrebbe dato più dati agli estremi ([[2026-09-28 - Lecture 6]]) |
| **Isn't filtering and tooltips something Excel can do?** | "Yes, so that's not the point. The point is comparing two arbitrary subsets with the same encodings, and an explicit difference on the board." |
| **Which interaction concepts did you use?** | il mantra (histogram → brush → hover), multiple coordinated views in How games end, **dimming invece di hiding** in Results by Elo per conservare il context |
| **Why tabs and not one dashboard?** | un tab per task. *Prezzo:* non si vedono due viste insieme; il brush globale tiene il filtro costante |
| **Which data types?** | famiglia e ending nominal, range di Elo ordinal, result ordinal, casa = context a 2D |
| **What would you do differently?** | test con utenti prima; hue per gli ending; legend sulla differenza; survival a mossa fissa |

### ⭐ «What did you do yourself?», e l'AI

Il docente ha detto che, nell'era dell'AI, il contributo individuale lo vuole vedere ([[tasession14.mp4#t=1893|31:33]]). Il report **dichiara** l'uso di ChatGPT e Claude Code: per i prototipi e l'implementazione, e per le prime bozze delle sezioni 5 e 6. La risposta quindi parte da lì:

> "I built the web app. I used AI to write code and to prototype quickly, as we declared. Because prototypes were cheap we could throw them away: we dropped the rating-gap tab, the time-forfeit tab and a score-by-rating chart, and we replaced the openings scatterplot with intervals. The decisions about what to keep, and why, were ours, and I can defend any of them."

Funziona **solo se è vero per ogni chart**. Prima dell'esame, per ogni tab: chiudi questa nota e di' ad alta voce marks, channels, data type e l'alternativa scartata.

---

## Imprecisioni nel report consegnato

Non si possono più correggere, ma se le nota lui è meglio averle già viste:

- **T3 è chiamato in due modi**: nel testo «*locate* rather than *identify*», nella tabella dei task «*Identify* spatial distribution». Giusto è **locate**: dato il valore (dove c'è più attività), si cerca la casa.
- La **visualization pipeline** è citata come Berinato (2016). Berinato è il design space 2×2; la pipeline del corso è Haber & McNabb / Card ([[2026-08-24 - Lecture 1#3. La pipeline di visualizzazione (The Visualization Pipeline)]]).
- La tabella dei dati chiama il **result** *nominal*, mentre la sua color scale lo tratta come *ordinal*. La difesa è la seconda: 1, ½, 0.
- L'evaluation non c'è, e non è scritta fra le limitazioni.

---

## Checklist

- [ ] Pitch provato con il timer, sotto i 3 minuti, almeno tre volte ad alta voce.
- [ ] App aperta **su Compare groups con i due gruppi già impostati** (la scelta resta in localStorage, nello stesso browser).
- [ ] Piano B: il video del progetto in locale, più una slide con la board della differenza e l'insight.
- [ ] Per ogni tab: marks, channels, data type, alternativa scartata, un difetto con il rimedio.
- [ ] I compagni di gruppo hanno pitch con un focus diverso (senza accordarsi sui testi).
