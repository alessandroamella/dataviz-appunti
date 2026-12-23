# Exam Prep — la prova orale in una pagina

Il docente chiede di preparare a casa, per ogni lecture, **la struttura da dire in 1–1.5 minuti**, e poi di lasciar scegliere a lui dove scendere ([[2026-10-05 - Lecture 7#Cosa ne segue per prepararsi]]). Questa nota contiene quelle strutture, più il protocollo per la critique e una palestra per allenarsi.

Le parti da dire sono **in inglese**, perché è la lingua dell'esame: vanno provate ad alta voce. Non sono testi da imparare a memoria, perché le parole proprie valgono di più di quelle della slide. Le aperture e la scelta dei follow-up sono **mie**, costruite sulle note; quando una domanda viene dal docente è segnata con ⭐.

Formato, logistica e livello di dettaglio: [[2026-11-30 - Lecture 14#⭐ L'esame — TA session 14 (2/12)]].

**Come usarla:** estrai un numero da 1 a 14, di' l'apertura senza guardare, poi rispondi ai follow-up. Quello che non esce va riletto nella nota collegata.

---

## Lo schema che vale per ogni risposta

```
1. What it is, and why it exists          (one sentence)
2. The 2–4 families / options             (the map of the topic)
3. When to use which                      (data → expressiveness, task → effectiveness)
4. "Which one should I go into?"          (then: how it works → limit → remedy)
```

- «For which **kind of data**?» chiede l'**expressiveness**; «for which **task**?» chiede l'**effectiveness**. Scambiarle è l'errore che è costato di più nelle simulazioni.
- Dopo ogni *what* arriva un *how* o un *why*.
- Nomina per prima una tecnica che conosci a fondo: di solito è lì che scende.

---

## Le 14 aperture

### 1. Introduction — [[2026-08-24 - Lecture 1|nota]]

> "Visualization amplifies cognition: Card says it should do for the mind what cars do for the feet. The word means both a product, the image, and a process: raw data is analysed, filtered, mapped to geometry and rendered, and through interaction the user can go back to any of those stages. We need it because summary statistics hide structure, as in Anscombe's quartet or the Datasaurus, and because vision is our highest-bandwidth sense. It isn't only for storytelling: it supports every step of the analysis, from the sanity check on raw data to the final message."

**Da disegnare:** la pipeline con le frecce di ritorno.

| Follow-up | Risposta breve |
| --- | --- |
| The four quadrants of the design space? | conceptual vs. data-driven × exploratory vs. declarative (Berinato). The same line chart can sit in two of them |
| How would you show the ages in this room? | histogram, box, violin, bee swarm. The box plot hides bimodality; the histogram depends on the bins |
| Is storytelling the goal? | only the last step, once a pattern has been verified |

### 2. Visual Encoding — [[2026-08-31 - Lecture 2|nota]]

> "A chart is built from marks — points, lines, areas, volumes — whose channels, such as position, size or color, encode data. Which channel fits depends on the data type: categorical data can only be matched, ordinal also sorted, discrete also subtracted, continuous also interpolated. A mapping is expressive if it shows all the relations in the data and only those. It's effective if people can read it well for their task; there, Mackinlay's ranking helps, with position first for every data type. The two can conflict."

**Da disegnare:** la matrice operations × data types.

| Follow-up | Risposta breve |
| --- | --- |
| An example of the conflict? | single-hue vs. multi-hue scale: the first is more truthful, the second has more resolution |
| ⭐ What is wrong with the rainbow scale? | not perceptually equidistant, luminance not monotonic, not colorblind-safe |
| Is a version number quantitative? | no, it's an index: bars on it claim a difference that has no meaning |
| What does Gestalt add? | how marks are *grouped*: proximity, similarity, enclosure, connection… |

### 3. Basic Chart Types — [[2026-09-09 - Lecture 3|nota]]

> "Each basic chart makes a claim about its data. A scatterplot shows two quantitative attributes with the strongest channel, position. A line chart claims that I can interpolate between points, so x must be continuous. An area chart adds the claim that the area under the line means something, and stacking requires that the sum is meaningful. A bar chart encodes values by length, for categories. A histogram is about binned numbers. Those claims tell me what may go wrong: never cut the y-axis of a bar chart, but usually do cut it in a line chart."

**Da disegnare:** lo stesso asse tagliato su barre (mente) e su linea (aiuta).

| Follow-up | Risposta breve |
| --- | --- |
| Overplotting vs. overcrowding? | hidden points → transparency, jitter. Too many points → binning, splatterplot, heatmap |
| How do you choose the aspect ratio of a line chart? | banking to 45°, so that slope differences are easiest to see |
| How do you order the layers of a stacked area chart? | to minimise the wiggle that upper layers inherit |

### 4. Interaction — [[2026-09-14 - Lecture 4|nota]]

> "Data rarely fits on one screen, so we interact. Shneiderman's mantra is overview first, zoom and filter, then details on demand. To keep overview and detail together there are two strategies. Overview plus detail separates them, either in space with a minimap or in time with zooming. Focus plus context integrates them in one view, usually by distorting the context, as with a fisheye or a lens. If one view isn't enough, multiple coordinated views are linked, typically by brushing and linking."

**Da disegnare:** space-scale diagram con la traiettoria zoom-out → pan → zoom-in.

| Follow-up | Risposta breve |
| --- | --- |
| How does smooth navigation work? | zoom out until origin and target are both visible, pan, zoom in: the mental map survives |
| What is a lens, technically? | a second pipeline that reads from and writes to any stage of the base one, so lenses can be stacked |
| Name some rules for multiple views | diversity, complementarity, parsimony, consistency… why you need a second view, and what it costs |

### 5. Visualization Design — [[2026-09-21 - Lecture 5|nota]]

> "Design starts by abstracting the domain problem. Data abstraction separates context, where or when something was measured, from content, what was measured; it drives expressiveness. Task abstraction, for example with Andrienko's lookup, comparison and relation seeking, drives effectiveness. The process is the design activity framework: understand, ideate, make, deploy; for ideation we used the five design sheets. To validate, Munzner's nested model has four levels, each with its own threat and its own test."

**Da disegnare:** i quattro livelli annidati di Munzner.

| Follow-up | Risposta breve |
| --- | --- |
| ⭐ From a few weather stations to a continuous field? | inverse distance weighting: average of the neighbours weighted by inverse distance. Not "linear interpolation" |
| Elementary vs. synoptic tasks? | about single items vs. about sets and patterns |
| Why isn't a benchmark enough? | it validates only the algorithm; a wrong abstraction above it makes the rest useless |

### 6. Data Preprocessing — [[2026-09-28 - Lecture 6|nota]]

> "Visualizing bad data gives a convincing wrong picture, so there are three stages before mapping. Profiling finds the problems: formats, value ranges, placeholders, consistency. Wrangling repairs them: missing values, duplicates. Transformation makes the data usable, by sampling, aggregating or normalising. For missing values I can impute, which keeps the data complete but invents values, or amputate, which is honest but loses data. The best compromise is to impute and show explicitly what was imputed."

| Follow-up | Risposta breve |
| --- | --- |
| When do you delete, when do you impute? | rule of thumb: under 5% delete rows, 5–40% impute, above 40% drop the column |
| Stratified vs. quota sampling? | random within proportional strata vs. guaranteed minimum, not random |
| How do you simplify a line? | Douglas–Peucker: keep the point farthest from the segment, recurse |

### 7. Recap: the three models — [[2026-10-05 - Lecture 7|nota]]

> "Three models describe three phases. The nested model is about design: domain, abstraction, encoding, algorithm. The pipeline is about creation: from raw data to the image. Van Wijk's model is about use: data and specification give an image, perception turns it into knowledge, and knowledge drives exploration, which changes the specification. Its measure of value is knowledge gained over time. Expressiveness looks backwards, from the image to the data; effectiveness looks forward, to the user."

**Da disegnare:** van Wijk, tre blocchi data / visualization / user. ⭐ «Don't be shocked if I ask for this.»

### 8. Multivariate DataVis — [[2026-10-19 - Lecture 8|nota]]

> "I can't just add channels: after three to five they disturb each other. So there are dedicated layouts. With points: scatterplot matrix, RadViz, ternary plot. With lines: parallel coordinates for quantitative data, parallel sets for categorical. With nesting: trellis displays and mosaic plots. And glyphs or pixel-based displays. On an unknown dataset I'd start with a scatterplot matrix or parallel coordinates."

**Da disegnare:** due assi paralleli: correlazione positiva (linee parallele) e inversa (X).

| Follow-up | Risposta breve |
| --- | --- |
| Main limit of parallel coordinates? | only adjacent axes can be compared: reorder or repeat an axis. Clutter → alpha, bundling |
| ⭐ Why no brushing & linking in a trellis? | each item is in exactly one panel |
| ⭐ Why not a radar chart? | doesn't scale, its area is meaningless and depends on axis order |
| Parallel sets vs. Sankey? | cross-tabulated categories vs. flows, which may have losses and cycles |

### 9. Temporal DataVis — [[2026-10-26 - Lecture 9|nota]]

> "Time deserves its own techniques because it has structure: scale, ordinal to continuous; scope, points or intervals; arrangement, linear, cyclic or branching; and granularities, like days and weeks. Then I choose where time goes: time to space, for example line charts or small multiples, or time to time, which is animation. Space is better for comparing, animation for following change. For many series I'd use horizon graphs, for intervals the triangular model, for irregular events the time map."

**Da disegnare:** triangular model: un intervallo, x = centro, y = durata.

| Follow-up | Risposta breve |
| --- | --- |
| ⭐ Which techniques depend on ordering? | pixel-based, parallel coordinates, stacked area, horizon graph, matrix |
| What are the axes of a time map? | time since the previous event × time until the next |
| How does a horizon graph save space? | bands of color, negatives flipped, everything collapsed into one band |

### 10. Geospatial DataVis — [[2026-11-02 - Lecture 10|nota]]

> "On a map, position is already taken by the data context, and big regions dominate even if few people live there: land doesn't elect people. First I choose a projection: Mercator preserves angles, Mollweide areas, Werner distances from one point; none preserves everything. Then either I put data on the map — dot, flow, choropleth, isopleth — or I adapt the map to the data, a cartogram, or to the task, a metro map."

**Da disegnare:** lo stesso territorio come choropleth (confini dati) e isopleth (linee ricavate dai valori).

| Follow-up | Risposta breve |
| --- | --- |
| Choropleth vs. isopleth? | regions from the context (borders) vs. from the content (isolines) |
| ⭐ Which projection did you use, and why? | domanda sicura se nel progetto c'è una mappa: preparare la risposta |
| First thing you check on a choropleth? | normalisation, by the *right* population |
| Space and time together? | space-time cube, isochrone map, small multiples, animation |

### 11. Graph DataVis — [[2026-11-09 - Lecture 11|nota]]

> "A graph can be shown in three ways, depending on how I draw an edge. As a line: node-link diagrams, good for sparse graphs. As a cell: adjacency matrices, good for dense graphs and for attributes on edges. Or not at all: implicit layouts, where position shows the relation, such as treemaps for trees. Partially ordered sets have their own method, the Sugiyama framework."

**Da disegnare:** lo stesso piccolo graph come node-link e come matrix.

| Follow-up | Risposta breve |
| --- | --- |
| ⭐ How does force-directed layout work? | springs along edges attract, all pairs repel. O(n²) per iteration → Barnes-Hut; simulated annealing makes it converge |
| ⭐ What makes a matrix useful, and how do you get there? | ordering towards a near-Robinson matrix, minimising violations: count them, weigh by size, weigh also by index distance |
| ⭐ Squarified treemap? | sort by size, fill greedily keeping aspect ratios near 1 |
| Sugiyama's steps? | layer assignment with dummy nodes → crossing reduction → horizontal coordinates |

### 12. 3D DataVis — [[2026-11-16 - Lecture 12|nota]]

> "3D can mean three things: abstract variables on three axes, data that is really spatial, or gratuitous 3D, which is never fine. The problems are occlusion, perspective distortion, navigation and data size. But depth can help: when the data is three-dimensional, when I need its spatial context, or in immersive and situated settings. Which depth cues I get depends on the display: a print has only the pictorial ones, a headset adds stereo and motion parallax. The usual answer is 3D for orientation, linked 2D for comparing values."

| Follow-up | Risposta breve |
| --- | --- |
| Situated vs. embedded? | a whole chart placed on site vs. single marks on the objects themselves |
| Strongest depth cue? | occlusion, but it only gives order, not distance |
| Is a 3D bar chart ever OK? | on a terrain or map it can be: ask whether the third axis is data geometry or encoding |

### 13. Visual Analytics — [[2026-11-23 - Lecture 13|nota]]

> "Visual analytics combines automated analysis with interactive visualization, so that computer and human each do what they're good at; the visualization mediates. The trouble is time: interaction needs answers in a second, or 100 milliseconds for direct manipulation, and big computations take longer. Progressive visual analytics therefore shows intermediate results, by chunking the data, which is incremental, or the process, which is iterative."

**Da disegnare:** la linea del tempo Response → Reliable → Stable → Complete.

| Follow-up | Risposta breve |
| --- | --- |
| The three user roles? | observer (watches), searcher (stops early), explorer (steers while it runs) |
| What's the risk? | concluding from partial results → progressive guards, visible uncertainty |
| Why not chunk both data and process? | the user no longer knows what to trust |

### 14. Recap: the lexicon — [[2026-11-30 - Lecture 14|nota]]

> "Given a dataset, I classify and count its attributes: quantitative, qualitative, temporal, spatial. If there's a standard chart I check its precondition, for example one value per timestamp for a line chart. If not, I recombine: a trellis takes one qualitative attribute away, binning turns a quantitative one into categories. That gives me what is expressive. Then the task decides which option is effective."

**Per allenarsi:** prendi una riga a caso delle tabelle in [[2026-11-30 - Lecture 14#Il visualization lexicon]], copri la colonna *Chart* e rispondi.

---

## La critique

La sequenza di apertura è in [[2026-11-30 - Lecture 14#Come si muove l'esaminatore]], il catalogo completo degli errori in [[2026-10-26 - Lecture 9#⭐ Il catalogo dei problemi (dalla lavagna)]]. Qui le frasi:

| Momento | Frase |
| --- | --- |
| Prendere tempo | "May I have a minute to look at it?" |
| Classificare | "This is a … . The marks are … ; position encodes … , color encodes … ." |
| Dichiarare le assunzioni | "I assume it's for a lay audience, and that the task is to compare … ." |
| Expressiveness | "This claims something the data doesn't say: … is categorical, but it's on a magnitude channel." |
| Effectiveness | "The mapping is true but hard to read, because … ." |
| Migliorare (**per ogni difetto**) | "I would instead … , because … ." |
| Chiudere | "The most serious problem is … . What still works is … ." |

### Palestra

Sono visualizzazioni già in queste note: guarda **solo l'immagine**, parla per sei minuti con il timer, poi apri la soluzione.

I riquadri sono chiusi: aprine uno alla volta.

> [!question]- Critique 1
> ![[lecture03-viscrit01-gun-deaths-original-02.png]]
> Soluzione: [[2026-09-09 - Lecture 3#Vis critique 1 — Gun Deaths in Florida|apri dopo]]

> [!question]- Critique 2
> ![[lecture03-viscrit02-georgia-covid.png]]
> Soluzione: [[2026-09-09 - Lecture 3#Vis critique 2 — Georgia Covid-19 Numbers|apri dopo]]

> [!question]- Critique 3
> ![[lecture04-viscrit03-republican-primaries-02.png]]
> Soluzione: [[2026-09-14 - Lecture 4#Vis critique 3 — Republican Primaries 2016|apri dopo]]

> [!question]- Critique 4
> ![[lecture04-viscrit04-pandemics-original-02.png]]
> Soluzione: [[2026-09-14 - Lecture 4#Vis critique 4 — History of Pandemics|apri dopo]]

> [!question]- Critique 5
> ![[lecture05-viscrit05-displaced-people-02.png]]
> Soluzione: [[2026-09-21 - Lecture 5#Vis critique 5 — Displaced People|apri dopo]]

> [!question]- Critique 6
> ![[lecture05-viscrit06-covid-connected-scatter-02.png]]
> Soluzione: [[2026-09-21 - Lecture 5#Vis critique 6 — Yet another COVID graph|apri dopo]]

> [!question]- Critique 7
> ![[viscrit07-wireless-map-02.png]]
> Soluzione: [[2026-10-19 - Lecture 8#Vis critique 7 — Wireless Signal Map|apri dopo]]

> [!question]- Critique 8
> ![[viscrit08-education-map-02.png]]
> Soluzione: [[2026-10-19 - Lecture 8#Vis critique 8 — Educational Investment Map|apri dopo]]

> [!question]- Critique 9
> ![[viscrit09-religious-landscape-02.png]]
> Soluzione: [[2026-10-26 - Lecture 9#Vis critique 9 — America's Religious Landscape|apri dopo]]

> [!question]- Critique 10
> ![[viscrit10-wisconsin-bivariate-02.png]]
> Soluzione: [[2026-10-26 - Lecture 9#Vis critique 10 — Bivariate Map of Wisconsin|apri dopo]]

> [!question]- Critique 11
> ![[lecture10-viscrit11-beermap-02.png]]
> Soluzione: [[2026-11-02 - Lecture 10#Vis critique 11 — Beer Map of the US and the EU|apri dopo]]

> [!question]- Critique 12
> ![[lecture10-viscrit12-nomination-2012-02.png]]
> Soluzione: [[2026-11-02 - Lecture 10#Vis critique 12 — Republican Nomination 2012|apri dopo]]

> [!question]- Critique 13
> ![[lecture11-viscrit13-gun-deaths-02.png]]
> Soluzione: [[2026-11-09 - Lecture 11#Vis critique 13 — Number of Gun Deaths|apri dopo]]

> [!question]- Critique 14
> ![[lecture11-viscrit14-movies-original-02.png]]
> Soluzione: [[2026-11-09 - Lecture 11#Vis critique 14 — Top-10 Grossing Movies|apri dopo]]

> [!question]- Critique 15
> ![[lecture12-viscrit15-academic-stressors-02.png]]
> Soluzione: [[2026-11-16 - Lecture 12#Vis critique 15 — Students' Biggest Academic Stressors|apri dopo]]

> [!question]- Critique 16
> ![[lecture12-viscrit16-canadian-home-prices-02.png]]
> Soluzione: [[2026-11-16 - Lecture 12#Vis critique 16 — Canadian Home Prices|apri dopo]]

> [!question]- Critique 17 (chart usato in una simulazione d'esame)
> ![[exam-map-of-the-market-900.png]]
> Soluzione: [[2026-11-30 - Lecture 14#David|apri dopo]]

> [!question]- Critique 18 (chart usato in una simulazione d'esame)
> ![[exam-choropleth-hardest-places-1000.png]]
> Soluzione: [[2026-11-30 - Lecture 14#Markus|apri dopo]]
