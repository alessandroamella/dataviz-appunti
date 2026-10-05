# Black-hat hand-in: presenting the ugly chart, version 2

This is for **`blackhat_ugly2.png`** (made by `ugly2()` in `blackhat.py`). The first version and its guide, `blackhat_ugly.png` and `presentation_ugly.md`, are kept as they were.

**Category to write in the post: _The ugliest_.** Enter only this one. The lecturer said he has never seen a group win while trying for more than one category (lecture 6, black-hat briefing, [01:43:15]; the lecture 6 recording isn't in `vids/videos/`, so there is no link).

- **Hand-in:** `blackhat_ugly2.png`, posted as a PDF or image in a separate thread on the group's discussion board, by **8pm on Tuesday 29 September**.
- **Discussion:** in the TA session on Wednesday 30 September.

How to use this file: say the **Pitch** lines straight-faced, as if every choice were a careful, principled decision. If someone pushes back, or you're asked to list the mistakes, use the **Behind it** notes. That's what the lecture actually says, with the moment to rewatch.

---

## Opening line (about 20 s)

> "We were asked for a clear overview of temperature in four U.S. cities over more than 160 years. We focused on three things: making the numbers **precise**, making the figure **memorable**, and making sure **every design element has a purpose**, which is the principle of deliberate design from the lectures. Where we could, we also packed in extra information: the chart shows not only the temperature but also how it *changed*."

Deliberate design is one of the four guiding principles: "everything in our visualization is there for a purpose" (lecture 6 quiz recap, [06:39]). Quoting it while presenting this chart is the joke. Don't smile.

---

## Choice by choice

### 1. 3D columns

**Pitch:** "We used a three-dimensional column design to give the figure depth and a professional, report-ready look."

**Behind it:** 3D adds **occlusion** and **perspective distortion**: the bars' side panels hide their neighbours, and a bar's top face doesn't sit at its real value. The Steve Jobs 3D pie is the lecture's example of perspective distortion used to mislead ([[lecture02.mp4#t=4190|1:09:53]] onwards). Notes: [[2026-08-31 - Lecture 2#Le insidie del 3D]].

⚠️ For counting, 3D is **one** mistake, whatever it causes: "a 3D chart will only count as one issue" (briefing, [01:46:01]).

### 2. Bars for temperature, starting from 0

**Pitch:** "We followed the rule strictly: in a bar chart, you *never* cut the y-axis."

**Behind it:** the rule is real ([[tasession02.mp4#t=1139|19:02]]: "you never cut off the y-axis. Never, ever, never."). But the mistake is choosing bars at all:
- A bar's length says "this much of something, starting from zero". But 0 °C isn't "no temperature", so bar length from 0 °C means nothing. Temperature in °C is interval data: differences make sense, ratios don't.
- The right form is a line chart, where you *must* cut the axis so the change is visible ([[tasession02.mp4#t=1172|19:35]]).

Notes: [[2026-09-09 - Lecture 3#Come scalare l'asse Y?]].

### 3. The top band: 20.0 → 21.0

**Pitch:** "Most values are below 20 °C, but the interesting action is at the top. So we enhanced the resolution of the last band, like a zoom, to make the most recent peak readable."

**Behind it:** every band on the y-axis covers 5 degrees (0→5, 5→10…) except the last one, which covers 20→21 at the same height. **Above 20, one degree is drawn five times taller.**
- Only Dallas 2013 (20.45) goes above 20, so it towers over everything: its extra 0.45 °C is drawn like 2.25 °C.
- It's the uneven-scale mistake the TA session criticised: "jumps of one, then of two and here of six … not perceptually equidistant" ([[tasession02.mp4#t=4034|1:07:17]]).
- It's also a form of the lecturer's point that you can "squish your line into any shape you want" by choosing the scale ([[tasession02.mp4#t=1180|19:43]]).

Is it falsifying? No. The mapping is a defined transform and can be traced back, which is what the rules require ("a mapping that can be traced back … I'm doing a kind of a transform", briefing, [01:39:00]). And the printed value is still the real 20.45.

### 4. City order changes in every year group

**Pitch:** "Within each year, the cities are ranked by how much they warmed since the previous milestone. The most dynamic city always comes first."

**Behind it:** the order is by change since the previous year shown on the axis, largest first. 1850 has nothing before it, so it keeps the default order. That means the order is different in almost every group: '00 starts with Denver, '50 with Dallas, '75 and 2013 with Seattle. The legend's order matches none of them, so the reader has to find each city again every time.

This is the Georgia COVID chart critique, word for word: "the order within each group is inconsistent … we get these ever changing orders among the bars … this makes the reading of the chart cumbersome. I am a stickler for consistency" ([[lecture03_03.mp4#t=530|8:53]]). It's also on the critique slide (TA session 3, critique 2).

### 5. Bar width follows the change too

**Pitch:** "Bar width encodes momentum: the wider the bar, the stronger the warming since the previous milestone. Two variables in one mark, for maximum information density."

**Behind it:** width carries a *second* variable, change since the previous year, with no legend and no explanation.
- **Wider bars look like more temperature,** because a bar's area now depends on both its height and its width. Seattle 2013 (+2.23 °C, the widest bar) looks huge next to Seattle '50 (−1.18 °C, a sliver), even though both are around 7–10 °C.
- **This is what the lecture calls a lie factor:** the visual size isn't proportional to the value. That was the pandemics-bubbles critique ([[lecture04_crit.mp4#t=1639|27:19]]).
- **1850 has no "previous" year,** so its bars get a default width that means nothing.

### 6. Year labels: 1850, '00, '50, '75, 2000, 2013

**Pitch:** "We abbreviated the 20th-century years to save space and keep the axis clean."

**Behind it:**
- **Uneven gaps, equally spaced:** the gaps are 50, 50, 25, 25 and 13 years, but they're drawn the same width, as if time were a list of categories ([[tasession02.mp4#t=4034|1:07:17]], same point as in section 3).
- **Six hand-picked years:** single years picked by hand, not the whole series.
- **Mixed label formats:** some years in full, some abbreviated.
- **'00 next to 2000:** at a glance "'00" reads as 2000, so there seem to be two "2000"s.

### 7. The pie chart: "Share of Temperature by City (2013)"

**Pitch:** "To complement the trend, we added a pie chart showing each city's share of the total temperature in 2013."

**Behind it:** the calculation is each city's 2013 temperature divided by the sum of the four. For Dallas that's 20.45 / 58.82 = 34.8%. It means nothing:
- **A pie shows parts of a whole, and temperatures don't add up.** In the TA session: temperature is an *intensive* quantity, "you cannot add up temperatures", unlike rainfall ([[tasession02.mp4#t=623|10:26]]).
- **The percentages depend on the unit.** Celsius has an arbitrary zero. In Fahrenheit Dallas would be about 29%, and in Kelvin every city is about 25%.
- **The slices also have a drop shadow.**

Notes: [[2026-08-31 - Lecture 2#Sui pie chart (& donut chart)]].

### 8. Colours

**Pitch:** "We used a classic, widely recognised office palette, and gave Seattle a natural green, fitting for the Pacific Northwest."

**Behind it:**
- **Red-green trap.** Denver is burgundy and Seattle is olive green. For deuteranopes, the most common colour blindness, they collapse into two similar dark, muddy tones. A colour scale has to be colour-blind safe ([[lecture02.mp4#t=6334|1:45:37]]), and "it would have been a problem if red and green had been used together" ([[lecture03_02.mp4#t=402|6:45]]). A TA-session example makes the same criticism: "red and green beside each other" ([[tasession02.mp4#t=3455|57:38]]). Notes: [[2026-08-31 - Lecture 2#Color scale colorblind-safe]].
- **Colours against their meaning.** On a temperature chart, Dallas (the hottest city) is blue and Denver (one of the coldest) is red. The lecture on *semantic colour coding*: if something already has an inherent colour, use it; with semantic colours, people "are much quicker to perform the task" ([[lecture02.mp4#t=7784|2:09:47]]).
- **Low contrast, down to camouflage.** Dallas is the same blue as the photo's sky and sea, so its bars nearly disappear into the background; the pastel Oklahoma City bars sit on a busy photo. The lecturer: "That's not just ugly. That already makes the chart slightly inaccessible" ([[tasession02.mp4#t=102|1:45]]).

### 9. Oklahoma City: three different colours

**Pitch:** don't mention it. It's small enough that nobody notices until they compare.

**Behind it:** Oklahoma City is pale cream in the bars (`#ffffcc`), but in the legend and the pie it's a light orange (`#ffdc9a`). So the legend doesn't match the bars it's supposed to explain, while the pie matches the legend and not the bars. That's the pandemics critique: "the colors of the balls do not match the colors of the labels" ([[lecture04_crit.mp4#t=1673|27:56]]).

Its percentage in the pie (29.3%) is **white on pale orange**, almost unreadable. The lecture's rule is a contrast of at least 3:1 between foreground and background ([[lecture02.mp4#t=6145|1:42:28]]).

### 10. The trend line

**Pitch:** "We added a trend line, and following the lecture's advice, we kept it in the background as a helper line so it doesn't disturb the reader."

**Behind it:** the lecturer really did say a trend line should sit "in the background as a helper line", dotted or greyed out ([[lecture03_01.mp4#t=3345|55:48]]). But:
- **"In the background" became *behind the bars*:** it's hidden for most of its length and only shows in the gaps between groups.
- **It's fitted on the position number (0, 1, 2 … 5), not the real years,** like Excel's category-axis trendline. With the uneven gaps, the slope is wrong: it implies about 0.15 °C per decade, while a fit on the real years gives about 0.11.
- **It's fitted on the *drawn* heights,** so Dallas 2013's stretched bar (section 3) pulls the end up. The line averages four cities at very different levels.
- **Its blue-to-red colour encodes nothing,** or at most repeats the time axis. That's colour "gratuitously thrown in" ([[tasession02.mp4#t=141|2:24]]).

### 11. The polar bear

**Pitch:** "We wanted readers to engage with the topic emotionally. Research shown in class says embellished charts are remembered much better than plain ones."

**Behind it:** this is **chart junk**. The lecturer mentions the memorability study himself ([[tasession02.mp4#t=860|14:23]]): people remembered the "monster" chart better two weeks later. That's the perfect straight-faced defence. But he also says chart junk makes the values hard to read and compare. Here it also adds:
- a low-resolution, heavily compressed JPEG;
- the photo stretched out of proportion;
- labels lost against its dark patches.

### 12. Thick black gridlines

**Pitch:** "Strong gridlines help readers extract precise values."

**Behind it:** "the grid lines in the background are big, black and bold … grid lines are helper lines … not in your face" ([[tasession02.mp4#t=217|3:40]]). Here the grid has more contrast than the data. Notes: [[2026-09-09 - Lecture 3#Devo usare le grid line?]].

### 13. Three fonts

**Pitch:** "We used typographic variety to create visual hierarchy."

**Behind it:**
- **The mix:** the title and numbers are in an Arial-like sans-serif, the "Year" axis title in a Times-like serif, and **only "Oklahoma City" in the legend** is in Comic Sans (Comic Neue).
- **It's his exact example:** "we have this sans serif font, … this Comic Sans font, and then we have a serif font down on this axis" ([[tasession02.mp4#t=126|2:09]]).
- **The odd one out:** a single Comic Sans legend entry looks like a copy-paste accident.

### 14. The value on every bar

**Pitch:** "Full transparency: every value is printed, to two decimals."

**Behind it:**
- **Clutter:** the labels are rotated and collide with the 3D tops, so some are unreadable. A bar chart's point is to compare lengths; if the reader has to read the numbers anyway, the chart does nothing.
- **Fake precision:** two decimals on the bars and ".0" on every y-axis tick, for data this coarse.

### 15. The legend, bottom right

**Pitch:** "We kept the legend compact and out of the way of the data."

**Behind it:** it's far from the bars and serves both charts, so the reader has to make a "round trip to the legend" ([[lecture04_crit.mp4#t=374|6:17]]). Its fixed order also never matches the reshuffled groups (section 4). Direct labels would avoid all of this. Notes: [[2026-08-31 - Lecture 2#Preferisci il direct labeling alle legend]].

### 16. "Temperature (degrees)"

**Pitch:** "We kept the axis label simple and international."

**Behind it:**
- **The unit shows up only at the very top:** the axis title just says "degrees", and only the 20.0°C and 21.0°C ticks carry the unit. The rest are bare numbers, and the one band they label is the stretched one (section 3). The TA session criticises a chart for missing units: "it also doesn't show the unit" ([[tasession02.mp4#t=550|9:13]]). Here it's worse, because the unit is inconsistent.
- **A missing tick label:** the 5 gridline has no label, so the reader has to guess the one step that has nothing written on it.
- **Mixed capitalisation:** lowercase "degrees" after a capitalised "Temperature", while every other title in the figure uses Title Case.

### 17. "Avarage" in the title

**Pitch:** don't mention it. Let someone spot it.

**Behind it:** a typo in the title. It's what makes the chart look like a real office chart. The title also says "Yearly … (1850 - 2013)", but the chart shows only six years.

---

## If they count the mistakes

Each row is one design decision, so it counts once, following the rules in the briefing:

| # | Mistake | Type |
|---|---|---|
| 1 | 3D columns (occlusion + perspective distortion) | wrong |
| 2 | Bars from 0 for an interval quantity (°C) that should be a line | bad |
| 3 | Non-linear y-axis: top band 20→21 drawn as tall as the 5-degree bands | wrong |
| 4 | City order reshuffled in every group (by change since previous year) | bad |
| 5 | Bar width encodes a second variable with no legend (lie factor) | wrong |
| 6 | Uneven years drawn equally spaced; single cherry-picked years | wrong |
| 7 | Mixed year formats ('00 next to 2000) | ugly |
| 8 | Pie chart of temperature "shares" (not part-to-whole, unit-dependent) | wrong |
| 9 | Red-green pair (Denver/Seattle), not colour-blind safe | bad |
| 10 | Colours against their meaning (hottest city blue, a cold city red) | bad |
| 11 | Low contrast: Dallas camouflaged in the photo's blue, pastel bars on a busy photo | bad |
| 12 | Legend and pie colour for Oklahoma City don't match its bars | bad |
| 13 | White label on pale orange in the pie (contrast < 3:1) | ugly |
| 14 | Trend line: behind the bars, fitted on position not years, meaningless gradient | wrong |
| 15 | Chart junk: stretched, compressed background photo | ugly |
| 16 | Heavy black gridlines | ugly |
| 17 | Three fonts, one of them Comic Sans on a single legend entry | ugly |
| 18 | Value on every bar, rotated and colliding, with fake precision | ugly |
| 19 | Legend far from the data; round trip | bad |
| 20 | Unit only on two ticks, missing from the axis title; inconsistent capitalisation | bad |
| 21 | Typo in the title; title promises the whole series | ugly |

The lecturer says the record is **7 mistakes in one chart** (briefing, [01:42:16]). We're not entering the "wrongest" category, but if it comes up, this table is the answer.

---

## Likely questions

- **"Is any data falsified?"** No. Every bar, label and pie slice uses the real `avg_temp` values from the CSVs. The stretched top band and the widths are defined, traceable transforms, which the rules allow (section 3). The printed values are the real ones.
- **"Why are the bars different widths?"** "Momentum: change since the previous milestone." The honest answer: a second variable on a channel that reads as size, with no legend (section 5).
- **"Why does the city order change?"** "Ranked by rate of change, most dynamic first." The honest answer: the Georgia mistake (section 4).
- **"Why does the axis jump from 20 to 21?"** "Enhanced resolution where it matters." The honest answer: a non-linear scale (section 3).
- **"What does the pie mean?"** Nothing, and that's the point: see section 7.
- **"Is it misleading?"** Not intentionally. It's hard to read rather than lying. The warming is still there (Dallas goes from 17.74 in 1850 to 20.45 in 2013), and even the trend line goes up.

---

## Closing line

> "In short, a precise, memorable and information-dense figure, where every element has a purpose."

Then stop talking.

### Optional

- `STACKED_YEAR_DIGITS = True` at the top of `blackhat.py` stacks each year's digits vertically (1/8/5/0), but only in the first version (`ugly()`). `ugly2()` uses the '00 / '50 / '75 labels instead.
