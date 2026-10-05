# Black-hat hand-in: presenting the ugly chart

**Category to write in the post: _The ugliest_.** Enter only this one. The lecturer said he has never seen a group win while trying for more than one category (lecture 6, black-hat briefing, [01:43:15]; the lecture 6 recording isn't in `vids/videos/`, so there is no link).

- **Hand-in:** `blackhat_ugly.png`, posted as a PDF or image in a separate thread on the group's discussion board, by **8pm on Tuesday 29 September**.
- **Discussion:** in the TA session on Wednesday 30 September.

How to use this file: say the **Pitch** lines straight-faced, as if every choice were a careful, principled decision. If someone pushes back, or you're asked to list the mistakes, use the **Behind it** notes. That's what the lecture actually says, with the moment to rewatch.

---

## Opening line (about 20 s)

> "We were asked for a clear overview of temperature in four U.S. cities over more than 160 years. We focused on three things: making the numbers **precise**, making the figure **memorable**, and making sure **every design element has a purpose**, which is the principle of deliberate design from the lectures."

Deliberate design is one of the four guiding principles: "everything in our visualization is there for a purpose" (lecture 6 quiz recap, [06:39]). Quoting it while presenting this chart is the joke. Don't smile.

---

## Choice by choice

### 1. 3D columns

**Pitch:** "We used a three-dimensional column design to give the figure depth and a professional, report-ready look."

**Behind it:** 3D adds **occlusion** and **perspective distortion**: the bars' side panels hide their neighbours, and a bar's top face doesn't sit at its real value. The Steve Jobs 3D pie is the lecture's example of perspective distortion used to mislead ([[lecture02.mp4#t=4190|1:09:53]] onwards). Notes: [[2026-08-31 - Lecture 2#Le insidie del 3D]].

⚠️ For counting, 3D is **one** mistake, whatever it causes: "a 3D chart will only count as one issue" (briefing, [01:46:01]).

### 2. A bar chart for temperature, with the axis from 0 to 25

**Pitch:** "We followed the rule strictly: in a bar chart, you *never* cut the y-axis."

**Behind it:** the rule is real ([[tasession02.mp4#t=1139|19:02]]: "you never cut off the y-axis. Never, ever, never."). But the mistake is choosing bars at all:
- A bar's length says "this much of something, starting from zero". But 0 °C isn't "no temperature", so bar length from 0 °C means nothing. Temperature in °C is interval data: differences make sense, ratios don't.
- The right form is a line chart, where you *must* cut the axis so the change is visible ([[tasession02.mp4#t=1172|19:35]]).
- On a 0–25 scale the roughly 1 °C of warming disappears.

Notes: [[2026-09-09 - Lecture 3#Come scalare l'asse Y?]].

### 3. "Key years" 1850, 1900, 1950, 1975, 2000, 2013

**Pitch:** "Instead of overwhelming the reader with 164 years, we selected six milestone years."

**Behind it:** the gaps are 50, 50, 25, 25 and 13 years, but they're drawn equally spaced, as if time were a list of categories. The TA session criticises exactly this kind of axis: "jumps of one, then of two and here of six … not perceptually equidistant" ([[tasession02.mp4#t=4034|1:07:17]]). It's also cherry-picked single years instead of the whole series.

### 4. The pie chart: "Share of Temperature by City (2013)"

**Pitch:** "To complement the trend, we added a pie chart showing each city's share of the total temperature in 2013."

**Behind it:** the calculation is each city's 2013 temperature divided by the sum of the four. For Dallas that's 20.45 / 58.82 = 34.8%. It means nothing:
- **A pie shows parts of a whole, and temperatures don't add up.** In the TA session: temperature is an *intensive* quantity, "you cannot add up temperatures", unlike rainfall ([[tasession02.mp4#t=623|10:26]]).
- **The percentages depend on the unit.** Celsius has an arbitrary zero. In Fahrenheit Dallas would be about 29%, and in Kelvin every city is about 25%.
- The slices also have a drop shadow.

Notes: [[2026-08-31 - Lecture 2#Sui pie chart (& donut chart)]].

### 5. Colours

**Pitch:** "We used a classic, widely recognised office palette, and gave Seattle a natural green, fitting for the Pacific Northwest."

**Behind it:**
- **Red-green trap.** Denver is burgundy and Seattle is olive green. For deuteranopes, the most common colour blindness, they collapse into two similar dark, muddy tones. A colour scale has to be colour-blind safe ([[lecture02.mp4#t=6334|1:45:37]]), and "it would have been a problem if red and green had been used together" ([[lecture03_02.mp4#t=402|6:45]]). A TA-session example makes the same criticism: "red and green beside each other" ([[tasession02.mp4#t=3455|57:38]]). Notes: [[2026-08-31 - Lecture 2#Color scale colorblind-safe]].
- **Low contrast.** The pastel Dallas and Oklahoma City bars sit on a busy photo. The lecturer: "That's not just ugly. That already makes the chart slightly inaccessible" ([[tasession02.mp4#t=102|1:45]]).

### 6. The polar bear

**Pitch:** "We wanted readers to engage with the topic emotionally. Research shown in class says embellished charts are remembered much better than plain ones."

**Behind it:** this is **chart junk**. The lecturer mentions the memorability study himself ([[tasession02.mp4#t=860|14:23]]): people remembered the "monster" chart better two weeks later. That's the perfect straight-faced defence. But he also says chart junk makes the values hard to read and compare. Here it also adds:
- a low-resolution, heavily compressed JPEG;
- the photo stretched out of proportion;
- labels lost against its dark patches.

### 7. Thick black gridlines

**Pitch:** "Strong gridlines help readers extract precise values."

**Behind it:** "the grid lines in the background are big, black and bold … grid lines are helper lines … not in your face" ([[tasession02.mp4#t=217|3:40]]). Here the grid has more contrast than the data. Notes: [[2026-09-09 - Lecture 3#Devo usare le grid line?]].

### 8. Three fonts

**Pitch:** "We used typographic variety to create visual hierarchy."

**Behind it:**
- **The mix:** the title and numbers are in an Arial-like sans-serif, the "Year" axis title in a Times-like serif, and **only "Oklahoma City" in the legend** is in Comic Sans (Comic Neue).
- **It's his exact example:** "we have this sans serif font, … this Comic Sans font, and then we have a serif font down on this axis" ([[tasession02.mp4#t=126|2:09]]).
- **The odd one out:** a single Comic Sans legend entry looks like a copy-paste accident.

### 9. The value on every bar

**Pitch:** "Full transparency: every value is printed, to two decimals."

**Behind it:**
- **Clutter:** the labels are rotated and collide with the 3D tops, so some are unreadable. A bar chart's point is to compare lengths; if the reader has to read the numbers anyway, the chart does nothing.
- **Fake precision:** two decimals on the bars and ".0" on every y-axis tick, for data this coarse.

### 10. The legend, bottom right

**Pitch:** "We kept the legend compact and out of the way of the data."

**Behind it:** it's far from the bars and serves both charts, so the reader has to make a "round trip to the legend" ([[lecture04_crit.mp4#t=374|6:17]]). Direct labels would avoid that. Notes: [[2026-08-31 - Lecture 2#Preferisci il direct labeling alle legend]].

### 11. "Temperature (Degrees)"

**Pitch:** "We kept the axis label simple and international."

**Behind it:** there's no unit (Celsius? Fahrenheit?). The TA session criticises a chart for this: "it also doesn't show the unit" ([[tasession02.mp4#t=550|9:13]]).

### 12. "Avarage" in the title

**Pitch:** don't mention it. Let someone spot it.

**Behind it:** a typo in the title. It's what makes the chart look like a real office chart.

---

## If they count the mistakes

Each row is one design decision, so it counts once, following the rules in the briefing:

| # | Mistake | Type |
|---|---|---|
| 1 | 3D columns (occlusion + perspective distortion) | wrong |
| 2 | Bars from 0 for an interval quantity (°C) that should be a line; the trend disappears | bad |
| 3 | Uneven years drawn equally spaced; single cherry-picked years | wrong |
| 4 | Pie chart of temperature "shares" (not part-to-whole, unit-dependent) | wrong |
| 5 | Red-green pair (Denver/Seattle), not colour-blind safe | bad |
| 6 | Low contrast (pastel bars on a busy photo) | bad |
| 7 | Chart junk: stretched, compressed background photo | ugly |
| 8 | Heavy black gridlines | ugly |
| 9 | Three fonts, one of them Comic Sans on a single legend entry | ugly |
| 10 | Value on every bar, rotated and colliding, with fake precision | ugly |
| 11 | Legend far from the data; round trip | bad |
| 12 | Missing unit | bad |
| 13 | Typo in the title | ugly |

The lecturer says the record is **7 mistakes in one chart** (briefing, [01:42:16]). We're not entering the "wrongest" category, but if it comes up, this table is the answer.

---

## Likely questions

- **"Is any data falsified?"** No. Every bar and the pie use the real `avg_temp` values from the CSVs; the only rule was not to falsify data. The pie percentages are computed from real numbers; they're just meaningless.
- **"What does the pie mean?"** Nothing, and that's the point: see section 4.
- **"Why these six years?"** "Milestones." The honest answer: arbitrary picks with uneven gaps, see section 3.
- **"Is it misleading?"** Not intentionally. It's hard to read rather than lying. The warming is still there (Dallas goes from 17.74 in 1850 to 20.45 in 2013); the 0–25 scale and the 3D just make it hard to see.

---

## Closing line

> "In short, a precise, memorable and fully transparent figure, where every element has a purpose."

Then stop talking.

### Optional

- `STACKED_YEAR_DIGITS = True` at the top of `blackhat.py` stacks each year's digits vertically (1/8/5/0). It's off right now. If you turn it on, add to section 3: "vertical labels save horizontal space".
