# The project at the exam — ChessViz

Part 1 of the exam: **3 minutes of a «sharp» pitch, then about 4 minutes of questions**. Rules and advice are in [[2026-11-30 - Lecture 14#⭐ The exam — TA session 14 (2/12)]] and [[2026-10-05 - Lecture 7#What follows for preparing]]. Here: the pitch, the decisions to defend, the weak points and how to answer.

Sources: the submitted report, the code and the app's JSON files. The numbers are taken from there. The expected questions and the answers are **mine**, except where marked ⭐ (a question actually asked by the lecturer in a mock exam or in class).

- App: <https://condotierro.github.io/DataVis-Project-Visualization-AU/>
- Group: Alessandro (implementation, §5 and §6 of the report), Dawid (tasks, related work, design discussion), Baran (sampling, preprocessing, the chess expert), Gaby (motivation, requirements). **Focus of the pitch: Compare groups.**

---

## The project in five lines

| | |
| --- | --- |
| **User** | a club player (or a coach) who wonders what changes between their level and the one above |
| **Data** | 100,000 Lichess games, rated 3+0 blitz, September 2026, Elo difference ≤ 100; **proportional** sampling in strata of 100 points |
| **Task** | T1 correlate (result × rating) · T2 compare & rank (opening) · T3 locate (where on the board) · T4 characterize distribution (how it ends) · **T5 compare two subsets** |
| **App** | one tab per task; a global brush on the rating filters everything, except Compare groups, which has its own selectors |
| **Insight** | the Caro-Kann, “to learn later”, at 1000–1399 scores for Black at least as well as any other family (49.1%, 95% CI 45.4–52.8) |

---

## The pitch (3 minutes, about 380 words)

Rehearse it with the timer. First the problem, then the **decisions**, with the app open: the results only serve to show that the decision worked.

> **[0:00 — Context, 40 s]** "ChessViz is for club players who want to know what separates them from stronger players. Lichess publishes every game, but existing tools show one position or one player at a time, never two populations side by side. We took 100,000 blitz games from September 2026, sampled proportionally over rating, and built one view per task: who wins, which openings work, where on the board things happen, how games end, and how two groups differ. A brush on the rating histogram filters the first four."
>
> **[0:40 — My part, 100 s]** "I built the web app, and I want to focus on the last view, Compare groups. We added it after our November presentation, where the feedback was that the visualization was too simple. The task is a synoptic comparison of two subsets, which the user defines by rating and opening.
> *[demo: A = 1000–1399 Caro-Kann, B = 1800–2199 Caro-Kann]*
> First decision: the groups have very different sizes, so everything is a share of the group, never a count. Second: to compare two heatmaps you'd have to remember one while reading the other. So the two boards share one color scale, and a third board encodes the difference explicitly, on a diverging scale because zero has a meaning. I use the chessboard itself as the layout because the square is the data's context, and players already know how to read it. Third: orange is always group A and blue always group B, in every chart. And for piece survival, each piece is filled up to how often it's still there at the end, with the number underneath, because the fill alone can't be read precisely."
>
> **[2:20 — Insight and limits, 40 s]** "What do you learn? With the Caro-Kann, results are almost the same in the two groups, but 29% of the lower-rated players never castle, against 18%. If I switch both groups to all openings, that gap stays, so it seems to come from rating, not from the opening. The main limitation is that we haven't tested it with users outside the group, so I can argue that the encoding is right, but not yet that it helps players improve."

**Why close with the limit?** Because the question about evaluation comes anyway. Said by you it shows awareness; if he asks it, it shows a gap.

---

## Compare groups: the decisions and the discarded alternative

![[project-compare-board.png]]
*Caro-Kann: share of moves per square in A (1000–1399) and B (1800–2199), and the difference. Orange = more in A, blue = more in B.*

| Decision | Discarded alternative | Why (first principle) |
| --- | --- | --- |
| **Shares**, not counts | absolute counts | 696 games against 2,302: with counts you would only see that B is bigger. It is the normalization of maps ([[2026-10-26 - Lecture 9#⭐ The catalogue of problems (from the board)]]) |
| **Explicit difference** in the third board | just two side-by-side heatmaps | *explicit encoding* instead of relying on memory (Gleicher 2018); juxtaposition alone forces the eyes to jump back and forth 64 times |
| **Same color scale** for A and B | one scale per board | same color = same share, otherwise the comparison is false: **expressiveness** |
| **Diverging** scale for the difference | sequential | there is a zero with a meaning ([[2026-08-31 - Lecture 2#Diverging color scales]]) |
| The chessboard as layout | bar chart of 64 squares | the square is the **data context** (where), the share is the **content**: position is already taken by the where, so the amount goes on color |
| **Square-root** color scale | linear | a few central squares (d4, e4, d5, e5) would squash the others. Some expressiveness is traded for effectiveness, as in the polio heatmap |
| Dot plot with the two groups on the same row | grouped bar | position on a common scale, and the **distance** between the dots is the difference |
| Orange / blue for A / B | red / green | hue = identity channel for a categorical variable; colorblind-safe pair |

![[project-survival.png]]
*Piece survival, group A. Each piece is filled from the bottom up to the percentage of games in which it is still on the board at the end; the number is written underneath. Idiom of van Dijk (2022).*

---

## The weak points, and how to answer

The lecturer **takes away the argument and sees what is left**. For each one: admit what is true, say why, say the improvement.

### ⭐ «How do you know it works? Did you test it with users?»

> "Not with anyone outside the group. Baran plays on Lichess, so he acted as our domain expert, and the only outside feedback was from the course presentation. In terms of the nested model, we can justify the encoding with principles and with the images themselves, but the domain and abstraction levels aren't validated. I'd start with five to eight club players at different ratings, give them tasks such as 'find the opening that works best at your level', and measure whether they answer correctly. Then I'd leave it with them for a few weeks, to see if they come back."

Levels and methods in [[2026-09-21 - Lecture 5#Evaluation: Munzner's nested model]].

### Doesn't the piece fill lie? (lie factor)

Yes, a little, and it is the most technical attack on Compare groups. The fill cuts the piece by **height**, but the eye sees the **area**, and the pieces have a wide base: filling half the height does not fill half the area.

> "You're right: height encodes the value, but people may read the area, and a piece is wider at the base. That's why the exact number is under every piece: the fill is for spotting which pieces stand out, the number is for reading. If precision were the main task I'd use a dot plot; the detail chart of the selected piece already shows survival as a line over rating."

### Survival and game length (confounding)

The games in A are shorter (31.2 moves against 37.5): **fewer moves, fewer captures, more pieces alive**. So “weaker players keep more of their pieces” does not follow from the chart.

> "Survival at the end of the game mixes two things, playing style and game length. The chart is correct, but the causal reading isn't. I'd add survival up to a fixed move, for example move 20."

⚠️ The video says that weaker players «hold on to their queen more»: that is exactly this reading. Better not to repeat it.

### Does the difference board exaggerate?

The scale adapts to the **maximum** difference of that comparison, so there is always a full-color square, even when the two groups are almost equal. Moreover it is square-root (it makes small differences visible) and **has no numeric legend**, only «orange: more in A, blue: more in B».

> "Fair point. In the example, the strongest square is c6, 4.0% against 3.3%, so less than one percentage point. The value is on hover, but a legend with numbers, or a fixed scale across comparisons, would be more honest."

### The habit bars don't share the same scale

Each habit has its own x-axis, because percentages and numbers of moves are mixed. So 29% and 0.14% have bars of almost the same length.

> "Bars compare A with B within one habit, which is the task. Across habits the length means nothing, so the value is written on every bar. It would be safer to group the percentages on one shared axis."

### ⚠️ Forest plot: «You cut the axis of a bar chart!»

![[project-openings-forest.png]]
*Black's win rate by family, 1000–1399. The axis runs from 40% to 60%; the dashed line is the mean.*

It is the most likely trap, because it looks like a bar chart with a cut axis.

> "These aren't bars from zero, they're 95% intervals. The value is encoded by the **position** of the two ends, not by the length, so the axis doesn't need a zero, as in a line chart. The length means uncertainty. The axis is fixed at 40 to 60, so it doesn't jump when you switch side."

Two ready concessions: **the point estimate is missing**, and the longer, and so more eye-catching, mark is the *less* reliable one. The improvement is a point with a thin line. If he asks why not a scatterplot: the first version was one, but the families with few games looked the most decisive.

### «You rank by one thing and show another»

The order is by *white wins − black wins*, while the bar shows the win rate of the side chosen. With many draws the two orders may not coincide.

> "The order stays fixed when you switch side, so each family keeps its place and you don't lose your mental map. The price is that the bars aren't perfectly sorted."

### Is the Caro-Kann insight solid?

The interval **crosses the mean**, and picking the best of 19 families favors whoever was lucky.

> "The data doesn't show that it's better than average. It shows no sign that it's worse, and that's enough to answer 'should I put it off?'. And the interval is what stops me from overclaiming."

### How games end: are the greys a magnitude channel?

![[project-endings.png]]
*Checkmate, resignation, draw in three greys, time forfeit in blue. The two stacked bars at the top filter the chart below.*

The ending is **categorical**, but three values out of four sit on a luminance scale, which suggests an order. It is the same mistake the lecturer corrected in Rasmus (“magnitude channel on categorical data”).

> "That's a weakness in expressiveness. We wanted one accent to pop out, time forfeit, because clock pressure is specific to blitz, and grey for the rest. But the greys suggest an order that isn't there. I'd use categorical hues of similar luminance."

In stacked bars only the segments at the ends share a common baseline: that is why checkmate and time forfeit are placed there. It is a decision to defend.

### White / grey / black in the results

Here, instead, the luminance is right: the result is **ordinal** (1, ½, 0 for white), and the colors are those of the pieces. White on a light background would get lost, hence the outline. The draws sit in the middle with no baseline, so they get a **line chart** of their own, with intervals.

---

## The other predictable questions

| Question | Short answer |
| --- | --- |
| ⭐ **How does it scale up?** | "The browser never sees games, only aggregates, so the files grow with the number of bins, not games. A hundred times more games only cost preprocessing, and the intervals get narrower. What doesn't scale is the number of **categories**: 19 families fit in a list, 200 wouldn't, so there's a drill-down. And comparing **more than two groups** would break the difference board." |
| ⭐ **Did you find anything interesting?** | the Caro-Kann; or T1: White's advantage **does not** grow with rating. *White − black* goes from 5.0 points (below 1000) to 2.6 (1800–2199) and rises again to 3.5 above 2200, while draws go from 2.8% to 7.1% |
| **Why only 3+0, and a gap ≤ 100?** | the same time pressure in every game; a single Elo average represents both. *Price:* no conclusions about bullet, rapid or lopsided games |
| **Is it representative?** | proportional, so it mirrors the population, but the extreme ratings have few games (2,554 below 1000) and wide intervals. **Quota sampling** would have given more data to the extremes ([[2026-09-28 - Lecture 6]]) |
| **Isn't filtering and tooltips something Excel can do?** | "Yes, so that's not the point. The point is comparing two arbitrary subsets with the same encodings, and an explicit difference on the board." |
| **Which interaction concepts did you use?** | the mantra (histogram → brush → hover), multiple coordinated views in How games end, **dimming instead of hiding** in Results by Elo to keep the context |
| **Why tabs and not one dashboard?** | one tab per task. *Price:* two views cannot be seen together; the global brush keeps the filter constant |
| **Which data types?** | family and ending nominal, Elo range ordinal, result ordinal, square = 2D context |
| **What would you do differently?** | test with users first; hue for the endings; a legend for the difference; survival at a fixed move |

### ⭐ «What did you do yourself?», and AI

The lecturer said that, in the age of AI, he wants to see the individual contribution ([[tasession14.mp4#t=1893|31:33]]). The report **declares** the use of ChatGPT and Claude Code: for the prototypes and the implementation, and for the first drafts of sections 5 and 6. So the answer starts from there:

> "I built the web app. I used AI to write code and to prototype quickly, as we declared. Because prototypes were cheap we could throw them away: we dropped the rating-gap tab, the time-forfeit tab and a score-by-rating chart, and we replaced the openings scatterplot with intervals. The decisions about what to keep, and why, were ours, and I can defend any of them."

It only works **if it is true for every chart**. Before the exam, for each tab: close this note and say out loud the marks, channels, data type and the discarded alternative.

---

## Inaccuracies in the submitted report

They can no longer be corrected, but if he spots them it is better to have already seen them:

- **T3 is named in two ways**: in the text «*locate* rather than *identify*», in the task table «*Identify* spatial distribution». The right one is **locate**: given a value (where there is most activity), you look for the square.
- The **visualization pipeline** is cited as Berinato (2016). Berinato is the 2×2 design space; the course's pipeline is Haber & McNabb / Card ([[2026-08-24 - Lecture 1#3. The visualization pipeline (The Visualization Pipeline)]]).
- The data table calls the **result** *nominal*, while its color scale treats it as *ordinal*. The defense is the second: 1, ½, 0.
- The evaluation is missing, and it is not written among the limitations.

---

## Checklist

- [ ] Pitch rehearsed with the timer, under 3 minutes, at least three times out loud.
- [ ] App open **on Compare groups with the two groups already set** (the choice stays in localStorage, in the same browser).
- [ ] Plan B: the project video locally, plus a slide with the difference board and the insight.
- [ ] For each tab: marks, channels, data type, discarded alternative, one flaw with its remedy.
- [ ] Group members have pitches with a different focus (without agreeing on the texts).
