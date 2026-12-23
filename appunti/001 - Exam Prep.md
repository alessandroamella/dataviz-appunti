# Exam Prep — the oral exam on one page

The lecturer asks us to prepare at home, for each lecture, **the structure to say in 1–1.5 minutes**, and then to let him pick where to go deeper ([[2026-10-05 - Lecture 7#What follows for preparing]]). This note contains those structures, plus the protocol for the critique and a practice set.

The parts to say are **in English**, because that is the language of the exam: they should be practiced out loud. They are not texts to learn by heart, because your own words are worth more than those on the slide. The openings and the choice of follow-ups are **mine**, built from the notes; when a question comes from the lecturer it is marked with ⭐.

Format, logistics and required level of detail: [[2026-11-30 - Lecture 14#⭐ The exam — TA session 14 (2/12)]].

**How to use it:** draw a number from 1 to 14, say the opening without looking, then answer the follow-ups. Whatever doesn't come out should be re-read in the linked note.

---

## The scheme that applies to every answer

```
1. What it is, and why it exists          (one sentence)
2. The 2–4 families / options             (the map of the topic)
3. When to use which                      (data → expressiveness, task → effectiveness)
4. "Which one should I go into?"          (then: how it works → limit → remedy)
```

- «For which **kind of data**?» asks for the **expressiveness**; «for which **task**?» asks for the **effectiveness**. Swapping them is the mistake that cost the most marks in the mock exams.
- Every *what* is followed by a *how* or a *why*.
- Name first a technique you know well: that is usually where they will go deeper.

---

## The 14 openings

### 1. Introduction — [[2026-08-24 - Lecture 1|note]]

> "Visualization amplifies cognition: Card says it should do for the mind what cars do for the feet. The word means both a product, the image, and a process: raw data is analysed, filtered, mapped to geometry and rendered, and through interaction the user can go back to any of those stages. We need it because summary statistics hide structure, as in Anscombe's quartet or the Datasaurus, and because vision is our highest-bandwidth sense. It isn't only for storytelling: it supports every step of the analysis, from the sanity check on raw data to the final message."

**To draw:** the pipeline with the return arrows.

| Follow-up | Short answer |
| --- | --- |
| The four quadrants of the design space? | conceptual vs. data-driven × exploratory vs. declarative (Berinato). The same line chart can sit in two of them |
| How would you show the ages in this room? | histogram, box, violin, bee swarm. The box plot hides bimodality; the histogram depends on the bins |
| Is storytelling the goal? | only the last step, once a pattern has been verified |

### 2. Visual Encoding — [[2026-08-31 - Lecture 2|note]]

> "A chart is built from marks — points, lines, areas, volumes — whose channels, such as position, size or color, encode data. Which channel fits depends on the data type: categorical data can only be matched, ordinal also sorted, discrete also subtracted, continuous also interpolated. A mapping is expressive if it shows all the relations in the data and only those. It's effective if people can read it well for their task; there, Mackinlay's ranking helps, with position first for every data type. The two can conflict."

**To draw:** the operations × data types matrix.

| Follow-up | Short answer |
| --- | --- |
| An example of the conflict? | single-hue vs. multi-hue scale: the first is more truthful, the second has more resolution |
| ⭐ What is wrong with the rainbow scale? | not perceptually equidistant, luminance not monotonic, not colorblind-safe |
| Is a version number quantitative? | no, it's an index: bars on it claim a difference that has no meaning |
| What does Gestalt add? | how marks are *grouped*: proximity, similarity, enclosure, connection… |

### 3. Basic Chart Types — [[2026-09-09 - Lecture 3|note]]

> "Each basic chart makes a claim about its data. A scatterplot shows two quantitative attributes with the strongest channel, position. A line chart claims that I can interpolate between points, so x must be continuous. An area chart adds the claim that the area under the line means something, and stacking requires that the sum is meaningful. A bar chart encodes values by length, for categories. A histogram is about binned numbers. Those claims tell me what may go wrong: never cut the y-axis of a bar chart, but usually do cut it in a line chart."

**To draw:** the same cut axis on bars (it lies) and on a line (it helps).

| Follow-up | Short answer |
| --- | --- |
| Overplotting vs. overcrowding? | hidden points → transparency, jitter. Too many points → binning, splatterplot, heatmap |
| How do you choose the aspect ratio of a line chart? | banking to 45°, so that slope differences are easiest to see |
| How do you order the layers of a stacked area chart? | to minimise the wiggle that upper layers inherit |

### 4. Interaction — [[2026-09-14 - Lecture 4|note]]

> "Data rarely fits on one screen, so we interact. Shneiderman's mantra is overview first, zoom and filter, then details on demand. To keep overview and detail together there are two strategies. Overview plus detail separates them, either in space with a minimap or in time with zooming. Focus plus context integrates them in one view, usually by distorting the context, as with a fisheye or a lens. If one view isn't enough, multiple coordinated views are linked, typically by brushing and linking."

**To draw:** space-scale diagram with the trajectory zoom-out → pan → zoom-in.

| Follow-up | Short answer |
| --- | --- |
| How does smooth navigation work? | zoom out until origin and target are both visible, pan, zoom in: the mental map survives |
| What is a lens, technically? | a second pipeline that reads from and writes to any stage of the base one, so lenses can be stacked |
| Name some rules for multiple views | diversity, complementarity, parsimony, consistency… why you need a second view, and what it costs |

### 5. Visualization Design — [[2026-09-21 - Lecture 5|note]]

> "Design starts by abstracting the domain problem. Data abstraction separates context, where or when something was measured, from content, what was measured; it drives expressiveness. Task abstraction, for example with Andrienko's lookup, comparison and relation seeking, drives effectiveness. The process is the design activity framework: understand, ideate, make, deploy; for ideation we used the five design sheets. To validate, Munzner's nested model has four levels, each with its own threat and its own test."

**To draw:** Munzner's four nested levels.

| Follow-up | Short answer |
| --- | --- |
| ⭐ From a few weather stations to a continuous field? | inverse distance weighting: average of the neighbours weighted by inverse distance. Not "linear interpolation" |
| Elementary vs. synoptic tasks? | about single items vs. about sets and patterns |
| Why isn't a benchmark enough? | it validates only the algorithm; a wrong abstraction above it makes the rest useless |

### 6. Data Preprocessing — [[2026-09-28 - Lecture 6|note]]

> "Visualizing bad data gives a convincing wrong picture, so there are three stages before mapping. Profiling finds the problems: formats, value ranges, placeholders, consistency. Wrangling repairs them: missing values, duplicates. Transformation makes the data usable, by sampling, aggregating or normalising. For missing values I can impute, which keeps the data complete but invents values, or amputate, which is honest but loses data. The best compromise is to impute and show explicitly what was imputed."

| Follow-up | Short answer |
| --- | --- |
| When do you delete, when do you impute? | rule of thumb: under 5% delete rows, 5–40% impute, above 40% drop the column |
| Stratified vs. quota sampling? | random within proportional strata vs. guaranteed minimum, not random |
| How do you simplify a line? | Douglas–Peucker: keep the point farthest from the segment, recurse |

### 7. Recap: the three models — [[2026-10-05 - Lecture 7|note]]

> "Three models describe three phases. The nested model is about design: domain, abstraction, encoding, algorithm. The pipeline is about creation: from raw data to the image. Van Wijk's model is about use: data and specification give an image, perception turns it into knowledge, and knowledge drives exploration, which changes the specification. Its measure of value is knowledge gained over time. Expressiveness looks backwards, from the image to the data; effectiveness looks forward, to the user."

**To draw:** van Wijk, three blocks data / visualization / user. ⭐ «Don't be shocked if I ask for this.»

### 8. Multivariate DataVis — [[2026-10-19 - Lecture 8|note]]

> "I can't just add channels: after three to five they disturb each other. So there are dedicated layouts. With points: scatterplot matrix, RadViz, ternary plot. With lines: parallel coordinates for quantitative data, parallel sets for categorical. With nesting: trellis displays and mosaic plots. And glyphs or pixel-based displays. On an unknown dataset I'd start with a scatterplot matrix or parallel coordinates."

**To draw:** two parallel axes: positive correlation (parallel lines) and inverse (X).

| Follow-up | Short answer |
| --- | --- |
| Main limit of parallel coordinates? | only adjacent axes can be compared: reorder or repeat an axis. Clutter → alpha, bundling |
| ⭐ Why no brushing & linking in a trellis? | each item is in exactly one panel |
| ⭐ Why not a radar chart? | doesn't scale, its area is meaningless and depends on axis order |
| Parallel sets vs. Sankey? | cross-tabulated categories vs. flows, which may have losses and cycles |

### 9. Temporal DataVis — [[2026-10-26 - Lecture 9|note]]

> "Time deserves its own techniques because it has structure: scale, ordinal to continuous; scope, points or intervals; arrangement, linear, cyclic or branching; and granularities, like days and weeks. Then I choose where time goes: time to space, for example line charts or small multiples, or time to time, which is animation. Space is better for comparing, animation for following change. For many series I'd use horizon graphs, for intervals the triangular model, for irregular events the time map."

**To draw:** triangular model: one interval, x = center, y = duration.

| Follow-up | Short answer |
| --- | --- |
| ⭐ Which techniques depend on ordering? | pixel-based, parallel coordinates, stacked area, horizon graph, matrix |
| What are the axes of a time map? | time since the previous event × time until the next |
| How does a horizon graph save space? | bands of color, negatives flipped, everything collapsed into one band |

### 10. Geospatial DataVis — [[2026-11-02 - Lecture 10|note]]

> "On a map, position is already taken by the data context, and big regions dominate even if few people live there: land doesn't elect people. First I choose a projection: Mercator preserves angles, Mollweide areas, Werner distances from one point; none preserves everything. Then either I put data on the map — dot, flow, choropleth, isopleth — or I adapt the map to the data, a cartogram, or to the task, a metro map."

**To draw:** the same territory as a choropleth (the borders are given) and as an isopleth (lines derived from the values).

| Follow-up | Short answer |
| --- | --- |
| Choropleth vs. isopleth? | regions from the context (borders) vs. from the content (isolines) |
| ⭐ Which projection did you use, and why? | a safe question if the project has a map: prepare the answer |
| First thing you check on a choropleth? | normalisation, by the *right* population |
| Space and time together? | space-time cube, isochrone map, small multiples, animation |

### 11. Graph DataVis — [[2026-11-09 - Lecture 11|note]]

> "A graph can be shown in three ways, depending on how I draw an edge. As a line: node-link diagrams, good for sparse graphs. As a cell: adjacency matrices, good for dense graphs and for attributes on edges. Or not at all: implicit layouts, where position shows the relation, such as treemaps for trees. Partially ordered sets have their own method, the Sugiyama framework."

**To draw:** the same small graph as a node-link diagram and as a matrix.

| Follow-up | Short answer |
| --- | --- |
| ⭐ How does force-directed layout work? | springs along edges attract, all pairs repel. O(n²) per iteration → Barnes-Hut; simulated annealing makes it converge |
| ⭐ What makes a matrix useful, and how do you get there? | ordering towards a near-Robinson matrix, minimising violations: count them, weigh by size, weigh also by index distance |
| ⭐ Squarified treemap? | sort by size, fill greedily keeping aspect ratios near 1 |
| Sugiyama's steps? | layer assignment with dummy nodes → crossing reduction → horizontal coordinates |

### 12. 3D DataVis — [[2026-11-16 - Lecture 12|note]]

> "3D can mean three things: abstract variables on three axes, data that is really spatial, or gratuitous 3D, which is never fine. The problems are occlusion, perspective distortion, navigation and data size. But depth can help: when the data is three-dimensional, when I need its spatial context, or in immersive and situated settings. Which depth cues I get depends on the display: a print has only the pictorial ones, a headset adds stereo and motion parallax. The usual answer is 3D for orientation, linked 2D for comparing values."

| Follow-up | Short answer |
| --- | --- |
| Situated vs. embedded? | a whole chart placed on site vs. single marks on the objects themselves |
| Strongest depth cue? | occlusion, but it only gives order, not distance |
| Is a 3D bar chart ever OK? | on a terrain or map it can be: ask whether the third axis is data geometry or encoding |

### 13. Visual Analytics — [[2026-11-23 - Lecture 13|note]]

> "Visual analytics combines automated analysis with interactive visualization, so that computer and human each do what they're good at; the visualization mediates. The trouble is time: interaction needs answers in a second, or 100 milliseconds for direct manipulation, and big computations take longer. Progressive visual analytics therefore shows intermediate results, by chunking the data, which is incremental, or the process, which is iterative."

**To draw:** the timeline Response → Reliable → Stable → Complete.

| Follow-up | Short answer |
| --- | --- |
| The three user roles? | observer (watches), searcher (stops early), explorer (steers while it runs) |
| What's the risk? | concluding from partial results → progressive guards, visible uncertainty |
| Why not chunk both data and process? | the user no longer knows what to trust |

### 14. Recap: the lexicon — [[2026-11-30 - Lecture 14|note]]

> "Given a dataset, I classify and count its attributes: quantitative, qualitative, temporal, spatial. If there's a standard chart I check its precondition, for example one value per timestamp for a line chart. If not, I recombine: a trellis takes one qualitative attribute away, binning turns a quantitative one into categories. That gives me what is expressive. Then the task decides which option is effective."

**To practice:** take a random row from the tables in [[2026-11-30 - Lecture 14#The visualization lexicon]], cover the *Chart* column and answer.

---

## The critique

The opening sequence is in [[2026-11-30 - Lecture 14#How the examiner moves]], the full catalog of errors in [[2026-10-26 - Lecture 9#⭐ The catalogue of problems (from the board)]]. Here are the phrases:

| Moment | Phrase |
| --- | --- |
| Buying time | "May I have a minute to look at it?" |
| Classifying | "This is a … . The marks are … ; position encodes … , color encodes … ." |
| Stating assumptions | "I assume it's for a lay audience, and that the task is to compare … ." |
| Expressiveness | "This claims something the data doesn't say: … is categorical, but it's on a magnitude channel." |
| Effectiveness | "The mapping is true but hard to read, because … ." |
| Improving (**for each flaw**) | "I would instead … , because … ." |
| Closing | "The most serious problem is … . What still works is … ." |

### Practice set

These are visualizations that already appear in these notes: look at **the image only**, talk for six minutes with a timer, then open the solution.

The boxes are closed: open them one at a time.

> [!question]- Critique 1
> ![[lecture03-viscrit01-gun-deaths-original-02.png]]
> Solution: [[2026-09-09 - Lecture 3#Vis critique 1 — Gun Deaths in Florida|open later]]

> [!question]- Critique 2
> ![[lecture03-viscrit02-georgia-covid.png]]
> Solution: [[2026-09-09 - Lecture 3#Vis critique 2 — Georgia Covid-19 Numbers|open later]]

> [!question]- Critique 3
> ![[lecture04-viscrit03-republican-primaries-02.png]]
> Solution: [[2026-09-14 - Lecture 4#Vis critique 3 — Republican Primaries 2016|open later]]

> [!question]- Critique 4
> ![[lecture04-viscrit04-pandemics-original-02.png]]
> Solution: [[2026-09-14 - Lecture 4#Vis critique 4 — History of Pandemics|open later]]

> [!question]- Critique 5
> ![[lecture05-viscrit05-displaced-people-02.png]]
> Solution: [[2026-09-21 - Lecture 5#Vis critique 5 — Displaced People|open later]]

> [!question]- Critique 6
> ![[lecture05-viscrit06-covid-connected-scatter-02.png]]
> Solution: [[2026-09-21 - Lecture 5#Vis critique 6 — Yet another COVID graph|open later]]

> [!question]- Critique 7
> ![[viscrit07-wireless-map-02.png]]
> Solution: [[2026-10-19 - Lecture 8#Vis critique 7 — Wireless Signal Map|open later]]

> [!question]- Critique 8
> ![[viscrit08-education-map-02.png]]
> Solution: [[2026-10-19 - Lecture 8#Vis critique 8 — Educational Investment Map|open later]]

> [!question]- Critique 9
> ![[viscrit09-religious-landscape-02.png]]
> Solution: [[2026-10-26 - Lecture 9#Vis critique 9 — America's Religious Landscape|open later]]

> [!question]- Critique 10
> ![[viscrit10-wisconsin-bivariate-02.png]]
> Solution: [[2026-10-26 - Lecture 9#Vis critique 10 — Bivariate Map of Wisconsin|open later]]

> [!question]- Critique 11
> ![[lecture10-viscrit11-beermap-02.png]]
> Solution: [[2026-11-02 - Lecture 10#Vis critique 11 — Beer Map of the US and the EU|open later]]

> [!question]- Critique 12
> ![[lecture10-viscrit12-nomination-2012-02.png]]
> Solution: [[2026-11-02 - Lecture 10#Vis critique 12 — Republican Nomination 2012|open later]]

> [!question]- Critique 13
> ![[lecture11-viscrit13-gun-deaths-02.png]]
> Solution: [[2026-11-09 - Lecture 11#Vis critique 13 — Number of Gun Deaths|open later]]

> [!question]- Critique 14
> ![[lecture11-viscrit14-movies-original-02.png]]
> Solution: [[2026-11-09 - Lecture 11#Vis critique 14 — Top-10 Grossing Movies|open later]]

> [!question]- Critique 15
> ![[lecture12-viscrit15-academic-stressors-02.png]]
> Solution: [[2026-11-16 - Lecture 12#Vis critique 15 — Students' Biggest Academic Stressors|open later]]

> [!question]- Critique 16
> ![[lecture12-viscrit16-canadian-home-prices-02.png]]
> Solution: [[2026-11-16 - Lecture 12#Vis critique 16 — Canadian Home Prices|open later]]

> [!question]- Critique 17 (chart used in a mock exam)
> ![[exam-map-of-the-market-900.png]]
> Solution: [[2026-11-30 - Lecture 14#David|open later]]

> [!question]- Critique 18 (chart used in a mock exam)
> ![[exam-choropleth-hardest-places-1000.png]]
> Solution: [[2026-11-30 - Lecture 14#Markus|open later]]
