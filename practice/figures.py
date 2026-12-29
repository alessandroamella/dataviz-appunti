"""Draw the figures that explain an answer. Each function is one figure, and its name is the file name.

Usage: python3 practice/figures.py [films soil ...]   (no argument = all, written to practice/figures/)
"""
import sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
from matplotlib.colors import LinearSegmentedColormap, ListedColormap, to_rgb
from matplotlib.patches import Circle, Polygon, Rectangle
from matplotlib.path import Path as MPath

OUT = Path(__file__).resolve().parent / "figures"
INK, SOFT, GRID, BLUE, ORANGE, PURPLE, PALE = "#10222c", "#506570", "#d3dde1", "#0a80ad", "#d9540b", "#8a63c7", "#c3d0d6"
THREE = [BLUE, ORANGE, PURPLE]
plt.rcParams.update({
    "font.family": ["Inter", "DejaVu Sans"], "font.size": 10.5, "text.color": INK, "axes.labelcolor": SOFT, "axes.edgecolor": SOFT,
    "xtick.color": SOFT, "ytick.color": SOFT, "axes.spines.top": False, "axes.spines.right": False, "axes.titlesize": 11.5,
    "axes.titleweight": "bold", "axes.titlelocation": "left", "axes.titlepad": 9, "lines.linewidth": 2, "xtick.labelsize": 9.5, "ytick.labelsize": 9.5,
    "axes.prop_cycle": plt.cycler(color=THREE), "figure.dpi": 100, "savefig.dpi": 190, "figure.constrained_layout.use": True})
FIGS = {}


def figure(rows=1, cols=2, size=(7.6, 3.2), made=True, **kw):
    """Register a figure. made: the numbers are invented for the example, and the figure says so."""
    def wrap(f):
        def run():
            fig, axs = plt.subplots(rows, cols, figsize=size, **kw)
            f(*np.ravel(axs))
            if made:
                fig.supxlabel("Made-up data", x=.995, ha="right", fontsize=8.5, color=SOFT)
            fig.savefig(OUT / f"{f.__name__}.png", facecolor="white")
            plt.close(fig)
        FIGS[f.__name__] = run
        return run
    return wrap


rng = lambda s=1: np.random.default_rng(s)


def bare(*axs):
    for a in axs:
        a.set_xticks([]); a.set_yticks([])
        for s in a.spines.values():
            s.set_visible(False)


def lum(c):
    c = np.asarray(c)[..., :3]
    lin = np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
    y = lin @ [.2126, .7152, .0722]
    return 116 * np.where(y > .008856, np.cbrt(y), 7.787 * y + 16 / 116) - 16


# ---------- L01, L02 ----------
@figure(2, 2, (7.6, 5))
def two_peaks(a, b, c, d):
    r = rng(4)
    x = np.r_[r.normal(24, 3, 110), r.normal(46, 5, 90)]
    a.boxplot(x, orientation="horizontal", widths=.5, patch_artist=True, boxprops=dict(facecolor=PALE), medianprops=dict(color=INK, lw=2)); a.set_yticks([])
    a.set_title("Box plot: the two peaks are gone", color=ORANGE)
    b.hist(x, np.arange(14, 62, 2), color=BLUE, ec="white"); b.set_title("Histogram, narrow bins")
    v = c.violinplot(x, orientation="horizontal", widths=.9, showextrema=False); v["bodies"][0].set(facecolor=BLUE, alpha=.8); c.set_yticks([]); c.set_title("Violin plot")
    level = {}
    for q in np.sort(x):
        k = round(q); n = level.get(k, 0); level[k] = n + 1
        d.plot(k, (n + 1) // 2 * (-1) ** n, "o", ms=4.2, color=BLUE)
    d.set_yticks([]); d.set_title("Beeswarm: every person")
    for q in (a, b, c, d):
        q.set_xlim(12, 62); q.set_xlabel("Age")


@figure()
def beeswarm(a, b):
    r = rng(2)
    x = r.lognormal(3.4, .45, 60000)
    a.plot(x, r.normal(0, 1, x.size) * np.exp(-((np.log(x) - 3.4) ** 2)), "o", ms=3, color=BLUE); a.set_yticks([]); a.set_title("One dot each: just a blob", color=ORANGE)
    b.hist(x, 50, range=(0, 120), color=BLUE, ec="white", lw=.4); b.set_yticks([]); b.set_title("Histogram: counts first, then draws")
    for q in (a, b):
        q.set_xlim(0, 120); q.set_xlabel("Income (thousands)")


@figure(1, 2, (7.6, 2.7))
def lightness_position(a, b):
    v = [32, 50, 43, 61, 47]; n = "ABCDE"
    cm = plt.get_cmap("Blues")
    for i, x in enumerate(v):
        a.add_patch(Rectangle((i, 0), .9, 1, color=cm(.15 + .8 * (x - 25) / 45))); a.text(i + .45, -.2, n[i], ha="center")
        b.plot([25, 70], [4 - i] * 2, color=GRID, lw=1); b.plot(x, 4 - i, "o", ms=10, color=BLUE)
    a.set(xlim=(0, 5), ylim=(-.4, 1.1)); bare(a); a.set_title("Lightness: is C darker than E?", color=ORANGE)
    b.set_yticks(range(5), n[::-1]); b.set_xlim(25, 70); b.spines["left"].set_visible(False); b.tick_params(axis="y", length=0); b.set_title("Position: E is 4 more than C")


@figure(2, 3, (7.6, 4.2), made=False, height_ratios=[1, 1.5])
def rainbow(*ax):
    x = np.linspace(0, 1, 256)
    for i, (name, t) in enumerate([("jet", "Rainbow"), ("Blues", "Single hue"), ("viridis", "Viridis")]):
        cm = plt.get_cmap(name); c = cm(x)[:, :3]; L = lum(c)
        g = np.repeat((L / 100)[:, None], 3, 1)
        ax[i].imshow(np.stack([c] * 6 + [np.ones_like(c)] + [g] * 6), aspect="auto"); bare(ax[i]); ax[i].set_title(t, color=ORANGE if i == 0 else INK)
        ax[i + 3].plot(x, L, color=ORANGE if i == 0 else BLUE, lw=2.5); ax[i + 3].set(ylim=(0, 100), xticks=[], xlabel="Value, low to high")
    ax[0].set_ylabel("Color\nand gray copy", fontsize=9.5); ax[3].set_ylabel("Lightness")
    ax[3].annotate("up and down:\nfalse borders", (.38, 88), (.42, 14), fontsize=9.5, color=ORANGE, arrowprops=dict(arrowstyle="-", color=ORANGE))
    ax[4].text(.08, 18, "only one direction", fontsize=9.5, color=SOFT); ax[5].text(.4, 18, "only one direction", fontsize=9.5, color=SOFT)


@figure(2, 2, (7.6, 5.6))
def films(a, b, c, d):
    r = rng(8)
    x, y = r.uniform(1960, 2024, 130), r.uniform(80, 190, 130)
    s = np.clip(r.normal(5.6, 1.7, 130), 1, 10)
    x, y, s = np.r_[x, 1972, 1995, 2008, 2019], np.r_[y, 120, 165, 95, 140], np.r_[s, 4.5, 4.3, 4.7, 4.5]
    band = LinearSegmentedColormap.from_list("b", [(0, "#8fa9b5"), (.3, "#d5dfe3"), (.334, ORANGE), (.444, ORANGE), (.478, "#dcd8d4"), (1, "#a59a90")])
    tab = plt.get_cmap("hsv")(r.permutation(s.size) / s.size)
    for q, col, t in ((a, dict(c=s, cmap=band, vmin=1, vmax=10), "Diverging, centered on 4 to 5"), (b, dict(c=s, cmap="viridis", vmin=1, vmax=10), "Sequential, multi-hue"),
                      (c, dict(c=s, cmap="Blues", vmin=1, vmax=10), "Sequential, single hue"), (d, dict(color=tab), "One hue for each film: no order")):
        m = q.scatter(x, y, s=34, ec="#7d8e96", lw=.4, **col); q.set_title(t, color=BLUE if q is a else INK); q.set(xticks=[], yticks=[], xlabel="Year", ylabel="Length")
        if q is not d:
            cb = q.figure.colorbar(m, ax=q, ticks=[1, 4, 5, 10], pad=.02, aspect=14); cb.set_label("Stars", fontsize=9.5); cb.outline.set_visible(False)


@figure(1, 2, (7.6, 3.4))
def equalize(a, b):
    r = rng(3)
    z = np.add.outer(np.sin(np.linspace(0, 5, 14)), np.cos(np.linspace(0, 6, 18))) * 2 + 12 + r.normal(0, .5, (14, 18)); z[4, 13] = 96
    m = a.imshow(z, cmap="viridis"); a.set_title("Linear: one outlier takes it all", color=ORANGE); a.figure.colorbar(m, ax=a, shrink=.8)
    rank = z.ravel().argsort().argsort().reshape(z.shape) / z.size
    m = b.imshow(rank, cmap="viridis"); b.set_title("Equalized: each tenth gets a tenth"); cb = b.figure.colorbar(m, ax=b, shrink=.8, ticks=[0, .25, .5, .75, .996])
    cb.set_ticklabels([f"{np.quantile(z, q):.0f}" for q in (0, .25, .5, .75, 1)])
    bare(a, b)


# ---------- L03 ----------
@figure()
def line_bars(a, b):
    n, v = ["Laptop", "Mobile", "Tablet", "Watch"], [42, 58, 31, 18]
    a.plot(n, v, "-o", color=ORANGE); a.set_title("A line: what is between two products?", color=ORANGE); a.set_ylim(0, 65)
    a.annotate("half a laptop,\nhalf a mobile?", (.5, 50), (1.35, 53), fontsize=9.5, color=SOFT, va="center", arrowprops=dict(arrowstyle="-", color=SOFT))
    o = np.argsort(v); b.barh([n[i] for i in o], [v[i] for i in o], color=BLUE, height=.6); b.set_title("Sorted bars: one value per product")


@figure(2, 2, (7.6, 4.8))
def truncated(a, b, c, d):
    n, v = ["A", "B", "C"], [92, 95, 98]
    for q, lo, t in ((a, 0, "Bars from zero: nearly the same"), (b, 90, "Cut axis: C looks four times A")):
        q.bar(n, v, color=BLUE if lo == 0 else ORANGE, width=.6); q.set_ylim(lo, 100); q.set_title(t, color=INK if lo == 0 else ORANGE)
    x = np.arange(24); y = 94 + 2 * np.sin(x / 3) + rng(1).normal(0, .5, 24)
    c.plot(x, y); c.set_ylim(0, 100); c.set_title("Line from zero: the change is hidden")
    d.plot(x, y); d.set_ylim(90, 98); d.set_title("Cut axis: the change is visible")


@figure()
def stacked_temp(a, b):
    m = np.arange(12); lo = 9 - 10 * np.cos(m / 6 * np.pi); hi = lo + 9 + 2 * np.sin(m / 6 * np.pi)
    a.stackplot(m, lo, hi, colors=[BLUE, ORANGE]); a.set_title("Stacked: the top is min + max", color=ORANGE); a.text(6, 49, "about 47 °C?", ha="center", fontsize=9.5); a.set_ylim(0, 56)
    b.plot(m, hi, color=ORANGE); b.plot(m, lo, color=BLUE); b.fill_between(m, lo, hi, color=PALE, alpha=.5, lw=0)
    b.text(11.2, hi[-1], "max", va="center"); b.text(11.2, lo[-1], "min", va="center"); b.set_title("Lines: each value stays readable"); b.set_ylim(-6, 34)
    for q in (a, b):
        q.set_xticks([0, 3, 6, 9], ["Jan", "Apr", "Jul", "Oct"]); q.set_ylabel("°C")


@figure(1, 3, (7.6, 3.2), width_ratios=[1, 1, 1.5])
def bar_rules(a, b, c):
    v = [6, 9, 7]
    a.bar(range(3), v, width=.98, color=ORANGE); a.set_title("Too thick, no gap", color=ORANGE)
    b.bar(np.arange(3) * 1.0, v, width=.24, color=ORANGE); b.set_title("Gap 300%", color=ORANGE)
    w = .62; c.barh(range(5), [9.5, 8, 7.4, 5, 3.2][::-1], height=w, color=BLUE); c.set_title("Long, gap about 60%")
    a.set_xticks([]); b.set_xticks([]); c.set_yticks([])
    for q in (a, b):
        q.set_yticks([0, 5, 10]); q.set_ylim(0, 10)
    c.set_xticks([0, 5, 10])


@figure(2, 2, (7.6, 5))
def overplot(a, b, c, d):
    r = rng(5)
    x, y = r.integers(1, 7, 900), np.clip(np.round(r.normal(3.5, 1.1, 900)), 1, 6)
    a.plot(x, y, "o", ms=6, color=ORANGE); a.set_title("Overplotting: one or a hundred?", color=ORANGE)
    b.plot(x + r.uniform(-.32, .32, 900), y + r.uniform(-.32, .32, 900), "o", ms=3.5, alpha=.45, mew=0, color=BLUE); b.set_title("Jitter and transparency")
    x = np.r_[r.normal(0, 1.1, 9000), r.normal(3, .6, 5000)]; y = np.r_[r.normal(0, 1.1, 9000), r.normal(2.4, .6, 5000)]
    c.plot(x, y, "o", ms=3, color=ORANGE); c.set_title("Overcrowding: too many points", color=ORANGE)
    d.hexbin(x, y, gridsize=26, cmap="Blues", mincnt=1, lw=.2); d.set_title("Binning shows two groups")
    for q in (a, b, c, d):
        q.set_xticks([]); q.set_yticks([])


@figure(3, 1, (7.6, 4.6), height_ratios=[1, .001, .62])
def banking(a, gap, b):
    y = np.arange(1925, 2025); v = 50 + 18 * np.sin((y - 1925) / 11 * 2 * np.pi) * (1 + .5 * np.sin(y / 9)) + rng(6).normal(0, 3, 100)
    gap.axis("off"); a.axis("off")
    q = a.inset_axes([.02, .05, .16, .84]); q.plot(y, v, color=ORANGE, lw=1.4); q.set(xticks=[1925, 2024], yticks=[]); q.set_title("Narrow: only spikes", color=ORANGE)
    b.plot(y, v, color=BLUE); b.set_yticks([]); a.text(.24, .45, "Same data, two frames.\nIn the narrow one, every slope is close to vertical.", transform=a.transAxes, color=SOFT, va="center"); b.set_title("Wide, slopes near 45°: you see each rise and fall")


@figure()
def lollipop(a, b):
    n, v = ["Rome", "Paris", "Berlin", "Oslo"][::-1], [16, 12, 10, 6][::-1]
    a.barh(n, v, color=ORANGE, height=.6); a.set_title("Bars: 16 °C looks like an amount", color=ORANGE)
    b.hlines(n, 0, v, color=PALE, lw=1.5); b.plot(v, n, "o", ms=11, color=BLUE); b.set_title("Lollipop: a position on a scale"); b.set_xlim(0, 17.6)
    for q in (a, b):
        q.set_xlabel("Average temperature (°C)")


@figure(1, 1, (7.6, 3.7))
def windrose(a):
    a.axis("off"); d = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]; v = [4, 3, 5, 4, 7, 12, 10, 6]
    p = a.figure.add_axes([.02, .03, .42, .8], projection="polar"); p.set_theta_zero_location("N"); p.set_theta_direction(-1)
    p.bar(np.arange(8) * np.pi / 4, v, width=.62, color=BLUE); p.set_xticks(np.arange(8) * np.pi / 4, d); p.set_yticks([5, 10], []); p.grid(color=GRID); p.spines["polar"].set_color(GRID)
    q = a.figure.add_axes([.56, .2, .42, .6]); q.set_in_layout(False); p.set_in_layout(False); q.bar(["A", "B", "C", "D", "E", "F", "G", "H"], v, color=PALE); q.set_yticks([])
    a.text(0, 1.04, "Wind: the circle is in the data", weight="bold", fontsize=11.5, transform=a.transAxes); a.text(.56, 1.04, "Companies: bars compare better", weight="bold", fontsize=11.5, transform=a.transAxes)


# ---------- L04, L05 ----------
@figure(2, 2, (7.6, 4.6))
def consistency(a, b, c, d):
    yr = np.arange(5)
    for q, e, cols in ((a, b, ((BLUE, ORANGE), (ORANGE, BLUE))), (c, d, ((BLUE, ORANGE), (BLUE, ORANGE)))):
        q.bar(["1st", "2nd", "3rd"], [40, 35, 18], .6, color=cols[0][0]); q.bar(["1st", "2nd", "3rd"], [24, 40, 60], .6, bottom=[40, 35, 18], color=cols[0][1])
        e.plot(yr, [20, 26, 29, 37, 44], color=cols[1][0]); e.plot(yr, [60, 57, 52, 44, 39], color=cols[1][1]); e.text(4.1, 45, "survived", va="center"); e.text(4.1, 37.5, "died", va="center")
        q.text(0, 20, "survived", ha="center", color="white", fontsize=9); q.text(2, 45, "died", ha="center", color="white", fontsize=9)
        q.set_yticks([]); e.set_yticks([]); e.set_xticks([]); e.set_xlim(0, 5)
    a.set_title("Inconsistent: survivors are blue here …", color=ORANGE); b.set_title("… and orange here", color=ORANGE); c.set_title("Consistent: blue in this view …"); d.set_title("… and in this one")


@figure(1, 3, (7.6, 3))
def brushing(a, b, c):
    r = rng(7); x = r.normal(0, 1, 90); y = .7 * x + r.normal(0, .7, 90); g = np.where(x + r.normal(0, .8, 90) > .4, 2, np.where(r.random(90) > .5, 1, 0)); z = r.normal(0, 1, 90) - .9 * x
    s = (x > .5) & (x < 2.2) & (y > .3) & (y < 2)
    for q, u, v, t in ((a, x, y, "Brush here …"), (b, x, z, "… and it lights up here")):
        q.plot(u[~s], v[~s], "o", ms=5, color=PALE); q.plot(u[s], v[s], "o", ms=5, color=ORANGE); q.set(xticks=[], yticks=[]); q.set_title(t)
    a.add_patch(Rectangle((.5, .3), 1.7, 1.7, fill=False, ec=ORANGE, lw=1.6))
    al, se = np.bincount(g, minlength=3), np.bincount(g[s], minlength=3)
    c.bar(["P", "Q", "R"], al, .6, color=PALE); c.bar(["P", "Q", "R"], se, .6, color=ORANGE); c.set_yticks([]); c.set_title("… and here")


@figure(1, 3, (7.6, 3))
def lookup(a, b, c):
    x = np.arange(60); y = 200 + 28 * np.sin(x / 8) + x * .5 - 12 + rng(9).normal(0, 2, 60); y = np.convolve(np.pad(y, 2, "edge"), np.ones(5) / 5, "valid")
    for q in (a, b, c):
        q.plot(x, y, color=BLUE); q.set(xticks=[], ylim=(155, 250), xlabel="Date"); q.set_yticks([200], ["$200"])
    a.plot([12, 12, 0], [155, y[12], y[12]], "--", color=ORANGE, lw=1.4); a.plot(12, y[12], "o", color=ORANGE); a.set_yticks([200, y[12]], ["$200", f"${y[12]:.0f}"]); a.set_title("Lookup:\ndate → value")
    k = np.where(np.diff(np.sign(y - 200)))[0]; b.axhline(200, ls="--", color=ORANGE, lw=1.4); b.vlines(k + .5, 155, 200, color=ORANGE, ls="--", lw=1.4); b.plot(k + .5, [200] * len(k), "o", color=ORANGE); b.set_title("Inverse lookup:\nvalue → dates", color=BLUE)
    c.plot(x, np.polyval(np.polyfit(x, y, 1), x), color=ORANGE, lw=2.6); c.set_title("Synoptic:\nthe whole trend")


def grid(px, py, f):
    X, Y = np.meshgrid(np.linspace(0, 1, 220), np.linspace(0, 1, 220)); return f(np.hypot(X[..., None] - px, Y[..., None] - py) + 1e-6)


@figure(1, 2, (7.6, 3.7))
def soil(a, b):
    r = rng(12); px, py = r.uniform(.06, .94, 10), r.uniform(.06, .94, 10); k = np.array([0, 1, 2, 0, 1, 2, 0, 1, 2, 1])
    a.imshow(grid(px, py, lambda d: k[d.argmin(-1)]), origin="lower", extent=(0, 1, 0, 1), cmap=ListedColormap(["#a9d3e0", "#f3c3a5", "#d8caec"]))
    for i in range(10):
        a.plot(px[i], py[i], "o", ms=6, color=INK, mec="white"); a.annotate(["clay", "sand", "silt"][k[i]], (px[i], py[i]), (0, -13), textcoords="offset points", ha="center", fontsize=9)
    a.set_title("Soil: take the nearest place"); t = np.round(12 + 8 * px - 5 * py + r.normal(0, 1, 10))
    b.imshow(grid(px, py, lambda d: (t / d**2).sum(-1) / (1 / d**2).sum(-1)), origin="lower", extent=(0, 1, 0, 1), cmap="Blues")
    for i in range(10):
        b.plot(px[i], py[i], "o", ms=6, color=INK, mec="white"); b.annotate(f"{t[i]:.0f}°", (px[i], py[i]), (0, -13), textcoords="offset points", ha="center", fontsize=9, color=INK, bbox=dict(fc="white", ec="none", pad=.6, alpha=.75))
    b.set_title("Temperature: weighted average"); bare(a, b)


# ---------- L06 ----------
@figure(2, 2, (7.6, 4.4))
def missing(a, b, c, d):
    y = np.array([50, 56, 63, 71, 78, 84, 92, 100.]); x = np.arange(8); g = 4
    k = x != g
    a.plot(x, np.where(k, y, 0), "-o", color=ORANGE); a.set_title("Drawn as zero: a crash that never was", color=ORANGE)
    b.plot(x[:g], y[:g], "-o", color=BLUE); b.plot(x[g + 1:], y[g + 1:], "-o", color=BLUE); b.set_title("Gap: honest, but the trend breaks")
    c.plot(x, y, "-o", color=ORANGE); c.set_title("Imputed, not marked: looks measured", color=ORANGE)
    d.plot(x[:g], y[:g], "-o", color=BLUE); d.plot(x[g + 1:], y[g + 1:], "-o", color=BLUE); d.plot(x[g - 1:g + 2], y[g - 1:g + 2], ":", color=BLUE); d.plot(g, y[g], "o", mfc="white", mec=BLUE, mew=2, ms=8, zorder=4); d.set_title("Imputed and marked: truthful and readable", color=BLUE); d.annotate("computed", (g, y[g]), (g + .4, y[g] - 34), color=SOFT, fontsize=9.5)
    for q in (a, b, c, d):
        q.set(ylim=(-6, 112), xticks=[], yticks=[0, 50, 100])


@figure(1, 4, (7.6, 3))
def sampling(*ax):
    r = rng(11); n = 200; g = np.repeat([0, 1, 2], [60, 120, 20]); xy = np.stack(np.meshgrid(range(10), range(20)), -1).reshape(-1, 2)
    def show(q, k, t):
        for i in range(3):
            m = g == i; q.plot(*xy[m & ~k].T, "o", ms=4.6, color=THREE[i], alpha=.18, mew=0); q.plot(*xy[m & k].T, "o", ms=4.6, color=THREE[i], mew=0)
        bare(q); q.set_title(t); [q.text(1.2 + 3.4 * i, -1.4, str((k & (g == i)).sum()), color=THREE[i], weight="bold", ha="center", va="top") for i in range(3)]; q.set(ylim=(-3.6, 20), xlim=(-1, 10.5))
    def take(c):
        k = np.zeros(n, bool)
        for i, m in enumerate(c):
            k[r.choice(np.where(g == i)[0], m, replace=False)] = True
        return k
    show(ax[0], np.ones(n, bool), "Everyone"); k = np.zeros(n, bool); k[r.choice(n, 40, replace=False)] = True; show(ax[1], k, "Random"); show(ax[2], take([12, 24, 4]), "Stratified"); show(ax[3], take([13, 14, 13]), "Quota")


@figure()
def benford(a, b):
    r = rng(1); d = np.arange(1, 10); e = np.log10(1 + 1 / d) * 100
    first = lambda v: np.bincount([int(str(int(i))[0]) for i in v], minlength=10)[1:] / len(v) * 100
    for q, v, t, c in ((a, 10 ** r.uniform(1, 6, 4000), "Many orders of magnitude: it fits", BLUE), (b, np.clip(r.normal(480, 130, 4000), 60, 999), "Votes per district: it can't fit", ORANGE)):
        q.bar(d, first(v), .7, color=c); q.plot(d, e, "o-", color=INK, lw=1.3, ms=4); q.set_xticks(d); q.set(xlabel="First digit", ylim=(0, 34)); q.set_title(t, color=INK if c == BLUE else c); q.set_yticks([0, 15, 30], ["0%", "15%", "30%"])
    a.text(2.4, 21, "Benford's law", fontsize=9.5); b.text(5.5, 28, "districts have\nsimilar sizes", fontsize=9.5, color=SOFT, va="center")


@figure(3, 1, (7.6, 4.4), sharex=True)
def peaks(a, b, c):
    r = rng(16); x = np.arange(200); y = np.cumsum(r.normal(0, .5, 200)); y[60] += 14; y[131] -= 11; y[132] -= 6
    pts = [0, 199]
    while len(pts) < 14:
        pts.sort(); e = np.abs(y - np.interp(x, pts, y[pts])); pts.append(int(e.argmax()))
    pts = np.sort(pts); rd = np.sort(np.r_[0, 199, r.choice([i for i in x if abs(i - 60) > 3 and abs(i - 131) > 3], 12, replace=False)])
    a.plot(x, y, color=SOFT, lw=1.3); a.set_title("All 200 points")
    for q, p, t, col in ((b, pts, "14 points, always the farthest from the line", BLUE), (c, rd, "14 random points: both peaks are lost", ORANGE)):
        q.plot(x, y, color=PALE, lw=1); q.plot(p, y[p], "-o", ms=5, color=col); q.set_title(t, color=INK if col == BLUE else col)
    for q in (a, b, c):
        q.set(xticks=[], yticks=[])


@figure()
def step(a, b):
    t, v = [0, 3, 8, 14, 20, 24], [18, 21, 17, 21, 18, 18]
    a.plot(t, v, "-o", color=ORANGE); a.set_title("Sloped: 19.7° was never set", color=ORANGE); a.plot(5, 19.4, "o", mfc="white", mec=ORANGE, mew=2, ms=8, zorder=4); a.set_title("Sloped: 19.4° was never set", color=ORANGE)
    b.step(t, v, where="post", color=BLUE); b.plot(t[:-1], v[:-1], "o", color=BLUE); b.set_title("Stepped: valid until the next message")
    for q in (a, b):
        q.set_xticks([0, 6, 12, 18, 24]); q.set(xlabel="Hour", ylim=(16, 22)); q.set_yticks([17, 19, 21], ["17°", "19°", "21°"])


# ---------- L07 ----------
@figure(2, 1, (7.6, 3), made=False)
def luminance(a, b):
    cols = [("#ffd800", "yellow"), ("#2030ff", "blue"), ("#e03a3a", "red"), ("#2b8f3c", "green"), ("#f2a7c3", "pink"), ("#16324a", "navy")]
    for q, gray in ((a, False), (b, True)):
        for i, (c, n) in enumerate(cols):
            g = lum(to_rgb(c)) / 100; q.add_patch(Rectangle((i, 0), .94, 1, color=[g] * 3 if gray else c)); q.text(i + .47, .5, n if not gray else f"{g * 100:.0f}", ha="center", va="center", color="white" if g < .6 else INK)
        bare(q); q.set(xlim=(0, 6), ylim=(0, 1))
    a.set_title("Hue differs"); b.set_title("The gray copy keeps only the lightness: red and green become nearly equal")


@figure()
def cities(a, b):
    n, v = ["Aarhus", "Lyon", "Porto", "Turin"], [[3, 4, 4.4, 5.2], [2, 2.7, 4, 4.3], [4.4, 4.2, 3.6, 3.1], [1, 1.8, 2.2, 3.7]]
    for q, cols, t in ((a, ["#b9dbe6", "#74b3c8", BLUE, "#0a3c4e"], "Shades: is Turin more than Aarhus?"), (b, [BLUE, ORANGE, PURPLE, "#6b7a1f"], "Hues: just four different cities")):
        for i in range(4):
            q.plot(v[i], color=cols[i], lw=2.6); q.text(3.08, v[i][-1], n[i], va="center")
        q.set(xticks=[], yticks=[], xlim=(0, 3.7)); q.set_title(t, color=ORANGE if q is a else INK)


@figure()
def spaghetti(a, b):
    r = rng(3); x = np.arange(60); wild = [np.cumsum(r.normal(0, 1.5, 60)) + r.normal(0, 3, 60) for _ in range(22)]; calm = [c + np.cumsum(r.normal(0, .12, 60)) for c in (-7, 0, 6)]
    for q, first, t in ((a, 0, "Calm lines first: covered"), (b, 1, "Calm lines last: visible")):
        for l in wild:
            q.plot(x, l, color="#9fb2bb", lw=1.8, zorder=2 - first)
        for l in calm:
            q.plot(x, l, color=ORANGE, lw=2.4, zorder=1 + first)
        q.set(xticks=[], yticks=[]); q.set_title(t, color=INK if first else ORANGE)


# ---------- L08 ----------
@figure(1, 2, (7.6, 3.4))
def five_attrs(a, b):
    r = rng(2); n = 45; x = r.normal(0, 1, n); y = x * .8 + r.normal(0, .6, n); s = 30 + 260 * r.random(n); c = r.random(n); k = r.integers(0, 3, n)
    for i, m in enumerate("os^"):
        a.scatter(x[k == i], y[k == i], s=s[k == i], c=c[k == i], cmap="viridis", marker=m, ec="white", vmin=0, vmax=1)
    a.set_title("Five channels: do color and size correlate?", color=ORANGE); a.set_title("5 attributes: do color, size correlate?", color=ORANGE)
    b.plot(x, y, "o", ms=6, color=BLUE); b.set_title("2 attributes: seen at once")
    for q in (a, b):
        q.set(xticks=[], yticks=[])


def pcp(q, data, names, cols, lw=1.4, alpha=.8):
    for row, c in zip(data, cols):
        q.plot(row, color=c, lw=lw, alpha=alpha)
    for i in range(len(names)):
        q.axvline(i, color=INK, lw=1.4)
    q.set_xticks(range(len(names)), names); q.set_yticks([]); q.set_xlim(-.05, len(names) - .95)
    for s in q.spines.values():
        s.set_visible(False)
    q.tick_params(axis="x", length=0)


@figure(2, 1, (7.6, 4.8))
def repeat_axis(a, b):
    r = rng(4); n = 26; w = r.random(n); f = lambda s, e: np.clip(.5 + s * (w - .5) + r.normal(0, e, n), 0, 1); hp, mpg, acc = f(.9, .08), f(-.9, .08), f(-.6, .16)
    col = [ORANGE if i > .5 else BLUE for i in w]
    pcp(a, np.c_[w, hp, mpg, acc], ["Weight", "Power", "MPG", "Accel."], col); a.set_title("Weight is only next to power")
    pcp(b, np.c_[hp, w, mpg, acc, w], ["Power", "Weight", "MPG", "Accel.", "Weight"], col); b.set_title("Weight drawn twice: next to power, MPG and acceleration"); 
    for i in (1, 4):
        b.get_xticklabels()[i].set(weight="bold", color=INK)


def ribbon(q, x0, x1, a0, a1, h, c, al=.6):
    m = (x0 + x1) / 2; C = MPath.CURVE4
    v = [(x0, a0), (m, a0), (m, a1), (x1, a1), (x1, a1 - h), (m, a1 - h), (m, a0 - h), (x0, a0 - h), (x0, a0)]
    q.add_patch(matplotlib.patches.PathPatch(MPath(v, [1, C, C, C, 2, C, C, C, 79]), fc=c, ec="none", alpha=al))


@figure(1, 2, (7.6, 3.6))
def sankey(a, b):
    bar = lambda q, x, y, h, t, c=INK, ha="center", dy=.35: (q.add_patch(Rectangle((x, y - h), .12, h, color=c)), q.text(x + .06, y + dy, t, ha=ha, fontsize=9.5))
    ribbon(a, .12, 2, 10, 10, 6, BLUE); ribbon(a, .12, 2, 4, 2.4, 2, ORANGE); ribbon(a, 2.12, 4, 10, 10, 4.4, BLUE); ribbon(a, 2.12, 4, 5.6, 4, 1.6, PURPLE)
    bar(a, 0, 10, 8, "Energy in"); bar(a, 2, 10, 6, "Machine"); bar(a, 4, 10, 4.4, "Product"); bar(a, 2, 2.4, 2, "", ORANGE); a.text(2.2, 1.3, "heat lost", fontsize=9.5); bar(a, 4, 4, 1.6, "", PURPLE); a.text(3.7, .9, "reused", ha="center", va="center", fontsize=9.5)
    ar = matplotlib.patches.FancyArrowPatch((4.06, 2.3), (2.06, 3.9), connectionstyle="arc3,rad=-.35", arrowstyle="-|>", mutation_scale=16, lw=3, color=PURPLE); a.add_patch(ar)
    a.set(xlim=(-.4, 4.6), ylim=(-.4, 11.4)); a.set_title("Sankey: flows can leave or go back")
    y = 10
    for l, w in (("Car", 6), ("Van", 4)):
        b.add_patch(Rectangle((0, y - w), .12, w, color=INK)); b.text(-.1, y - w / 2, l, ha="right", va="center", fontsize=9.5); y -= w
    y = 10
    for l, w in (("Front", 7), ("Rear", 3)):
        b.add_patch(Rectangle((3, y - w), .12, w, color=INK)); b.text(3.25, y - w / 2, l, va="center", fontsize=9.5); y -= w
    ribbon(b, .12, 3, 10, 10, 5, BLUE); ribbon(b, .12, 3, 5, 3, 1, BLUE); ribbon(b, .12, 3, 4, 5, 2, ORANGE); ribbon(b, .12, 3, 2, 2, 2, ORANGE)
    b.set(xlim=(-.8, 4), ylim=(-.4, 11.4)); b.set_title("Parallel sets: every item on every axis"); bare(a, b)


@figure(2, 1, (7.6, 5.4))
def trellis_splom(top, bot):
    r = rng(6); n = 90; x = r.normal(0, 1, n); y = .8 * x + r.normal(0, .6, n); z = -.7 * x + r.normal(0, .7, n); g = r.integers(0, 3, n)
    for q in (top, bot):
        q.axis("off")
    top.set_title("Trellis: each item is in one panel, so nothing else lights up"); bot.set_title("Scatterplot matrix: the same items light up in every panel")
    s = (x > .3) & (x < 1.6) & (y > .2) & (y < 1.7)
    for i in range(3):
        q = top.inset_axes([i / 3 + .01, 0, .3, .86]); m = g == i; h = s & m & (i == 0); q.plot(x[m & ~h], y[m & ~h], "o", ms=4, color="#9fb2bb"); q.plot(x[h], y[h], "o", ms=4.5, color=ORANGE); q.set(xlim=(-3, 3), ylim=(-3, 3), xticks=[], yticks=[]); q.text(-2.8, 2.5, f"Region {'ABC'[i]}", fontsize=9, va="top")
        if i == 0:
            q.add_patch(Rectangle((.3, .2), 1.3, 1.5, fill=False, ec=ORANGE, lw=1.5))
    for i, (u, v, l) in enumerate(((x, y, "weight, power"), (x, z, "weight, MPG"), (y, z, "power, MPG"))):
        q = bot.inset_axes([i / 3 + .01, 0, .3, .86]); q.plot(u[~s], v[~s], "o", ms=4, color="#9fb2bb"); q.plot(u[s], v[s], "o", ms=4.5, color=ORANGE); q.set(xlim=(-3, 3), ylim=(-3, 3.4), xticks=[], yticks=[]); q.text(-2.8, 3.2, l, fontsize=9, va="top")
        if i == 0:
            q.add_patch(Rectangle((.3, .2), 1.3, 1.5, fill=False, ec=ORANGE, lw=1.5))


@figure(1, 3, (7.6, 3.1))
def radar(a, b, c):
    v = dict(A=9, B=2, C=8, D=3, E=9, F=2)
    for q, o in ((a, "ABCDEF"), (b, "ACEBDF")):
        t = np.pi / 2 - np.arange(6) * np.pi / 3; p = np.c_[np.cos(t), np.sin(t)]
        for k in (3, 6, 9):
            q.add_patch(Polygon(p * k, fill=False, ec=GRID))
        q.add_patch(Polygon(p * [[v[k]] for k in o], fc=ORANGE, alpha=.45, ec=ORANGE, lw=2))
        for k, (i, j) in zip(o, p * 10.6):
            q.text(i, j, k, ha="center", va="center")
        q.set(xlim=(-12, 12), ylim=(-12, 12), aspect="equal"); bare(q)
    a.set_title("One axis order …", color=ORANGE); b.set_title("… and another one", color=ORANGE); c.barh(list(v)[::-1], list(v.values())[::-1], color=BLUE, height=.6); c.set_title("Bars: same data"); c.set_xticks([0, 5, 10])


# ---------- L09, L10 ----------
@figure(1, 2, (7.6, 3))
def gantt(a, b):
    t = [("Read", 0, 2.4), ("Sketch", 1.7, 2.1), ("Build", 3.3, 4.2), ("Test", 6.1, 2.6)][::-1]
    for i, (n, s, w) in enumerate(t):
        a.barh(i, w, left=s, color=BLUE, height=.5)
    a.set_yticks(range(4), [x[0] for x in t]); a.set(xticks=[0, 3, 6, 9], xlabel="Day"); a.set_title("Gantt chart: start and end at any instant")
    b.bar(["Mon", "Tue", "Wed", "Thu", "Fri"], [4, 6, 5, 8, 7], .6, color=PALE); b.set_yticks([]); b.set_title("Bars by weekday: fixed whole days"); a.set_title("Gantt: any start, any end")


@figure(1, 3, (7.6, 3))
def year_channel(a, b, c):
    r = rng(5); y = np.arange(9); u = 2 + y * .8 + r.normal(0, .8, 9); v = 3 + 2.4 * np.sin(y / 1.7) + r.normal(0, .3, 9)
    for i, m in enumerate("osD^v*Xph"):
        a.plot(u[i], v[i], m, ms=9, color=ORANGE)
    a.set_title("Shape: which is\nthe latest year?", color=ORANGE); b.scatter(u, v, c=y, cmap="Blues", vmin=-3, s=90, ec=SOFT, lw=.6); b.set_title("Lightness:\ndarker is later")
    c.plot(u, v, "-o", color=BLUE, ms=6); c.annotate("2016", (u[0], v[0]), (4, -14), textcoords="offset points", fontsize=9.5); c.annotate("2024", (u[-1], v[-1]), (-12, 9), textcoords="offset points", fontsize=9.5); c.set_title("Connected: the\npath shows the order")
    for q in (a, b, c):
        q.set(xticks=[], yticks=[]); q.margins(.14)


@figure(1, 2, (7.6, 3.4), made=False)
def longitude(a, b):
    a.plot([5, 355], [0, 0], "o", ms=10, color=BLUE); a.plot(180, 0, "X", ms=13, color=ORANGE); a.axhline(0, color=PALE, zorder=0); a.set_xticks([0, 180, 360], ["0°", "180°", "360°"]); a.set_ylim(-1, 1.6); a.set_yticks([]); a.spines["left"].set_visible(False)
    a.text(180, .3, "naive mean", ha="center"); a.text(5, .3, "5°"); a.text(355, .3, "355°", ha="right"); a.set_title("As plain numbers: 180°", color=ORANGE)
    b.add_patch(Circle((0, 0), 1, fill=False, ec=PALE, lw=2)); p = lambda d, r=1: (r * np.sin(np.radians(d)), r * np.cos(np.radians(d)))
    for d, c, m, t in ((355, BLUE, "o", ""), (5, BLUE, "o", ""), (0, INK, "|", ""), (180, ORANGE, "X", "naive mean")):
        b.plot(*p(d), m, ms=11, color=c, mew=2.5 if m == "|" else 1)
    b.text(*p(338, 1.17), "355°", ha="right"); b.text(*p(22, 1.17), "5°"); b.text(0, .74, "true middle: 0°", ha="center"); b.text(0, -.8, "naive mean", ha="center"); b.set(xlim=(-1.8, 1.8), ylim=(-1.2, 1.35), aspect="equal"); bare(b); b.set_title("On the globe: other side!")


# ---------- L11 ----------
def net(q, G, pos, c=BLUE, s=90, lw=1.4, labels=False):
    nx.draw_networkx_edges(G, pos, ax=q, edge_color="#8c9fa8", width=lw); nx.draw_networkx_nodes(G, pos, ax=q, node_color=c, node_size=s, edgecolors="white")
    if labels:
        nx.draw_networkx_labels(G, pos, ax=q, font_color="white", font_size=10, font_weight="bold")
    q.margins(.12); bare(q)


@figure(1, 2, (7.6, 3.3))
def forces(a, b):
    G = nx.connected_caveman_graph(4, 5); p = nx.spring_layout(G, seed=3, iterations=300); r = rng(1)
    net(a, G, {n: v * .05 + r.normal(0, .012, 2) for n, v in p.items()}, ORANGE); a.set(xlim=(-1, 1), ylim=(-1, 1)); a.set_title("Only springs: everything collapses", color=ORANGE); net(b, G, p); b.set_title("Springs and repulsion")


@figure(1, 2, (7.6, 3.3))
def crossings(a, b):
    G = nx.cubical_graph(); p = nx.planar_layout(G); r = rng(8)
    net(a, G, {n: r.uniform(-1, 1, 2) for n in G}, ORANGE); a.set_title("Many crossings", color=ORANGE)
    o = {}; sq = [(-1, -1), (1, -1), (1, 1), (-1, 1)]; cyc = [0, 1, 2, 3]
    for i, n in enumerate(cyc):
        o[n] = np.array(sq[i]) * 1.0; m = [k for k in G[n] if k not in cyc][0]; o[m] = np.array(sq[i]) * .42
    net(b, G, o); b.set_aspect("equal"); b.set_title("Same graph: no crossings, symmetric")


@figure(1, 2, (7.6, 3.3), made=False)
def k23(a, b):
    n = "ABCDE"; M = np.zeros((5, 5)); M[:2, 2:] = 1; M += M.T
    a.imshow(M, cmap=ListedColormap(["white", BLUE])); a.set_xticks(range(5), n); a.set_yticks(range(5), n); a.xaxis.tick_top(); a.tick_params(length=0)
    a.set_xticks(np.arange(6) - .5, minor=True); a.set_yticks(np.arange(6) - .5, minor=True); a.grid(which="minor", color=GRID); a.tick_params(which="minor", length=0); a.set_title("The matrix …")
    for s in a.spines.values():
        s.set_visible(False)
    G = nx.complete_bipartite_graph(2, 3); G = nx.relabel_nodes(G, dict(enumerate(n))); net(b, G, dict(A=(0, 2.4), B=(0, .6), C=(2, 3), D=(2, 1.5), E=(2, 0)), [BLUE, BLUE, ORANGE, ORANGE, ORANGE], 480, labels=True); b.set_title("… as a node-link diagram")


@figure(1, 2, (7.6, 3.2), made=False)
def lie_circles(a, b):
    for q, r2, t, c in ((a, 72, "As drawn: 6.4 times the area", ORANGE), (b, 28.5 * np.sqrt(726 / 474), "Correct: 1.5 times the area", BLUE)):
        for x, r, l in ((30, 28.5, "474"), (140, r2, "726")):
            q.add_patch(Circle((x, r), r, color=c, alpha=.85)); q.text(x, r, l, color="white", ha="center", va="center", weight="bold")
        q.set(xlim=(-5, 215), ylim=(-2, 146), aspect="equal"); bare(q); q.set_title(t, color=INK if q is b else c)


@figure(1, 2, (7.6, 2.9))
def barycenter(a, b):
    E = [(0, 3), (0, 2), (1, 2), (1, 1), (2, 0), (2, 1), (3, 0), (3, 3)]; low = {0: 0, 1: 1, 2: 2, 3: 3}
    m = {k: np.mean([u for u, v in E if v == k]) for k in range(4)}; o = sorted(m, key=m.get)
    for q, pos, t, c in ((a, low, "Before", ORANGE), (b, {k: i for i, k in enumerate(o)}, "Each node near the mean of its neighbors", BLUE)):
        n = sum((u1 - u2) * (pos[v1] - pos[v2]) < 0 for i, (u1, v1) in enumerate(E) for u2, v2 in E[:i])
        for u, v in E:
            q.plot([u, pos[v]], [1, 0], color="#8c9fa8", lw=1.5, zorder=1)
        q.plot(range(4), [1] * 4, "o", ms=15, color=INK); q.plot(range(4), [0] * 4, "o", ms=15, color=c)
        for k in range(4):
            q.text(k, 1, "ABCD"[k], color="white", ha="center", va="center", fontsize=9, weight="bold"); q.text(pos[k], -.01, k + 1, color="white", ha="center", va="center", fontsize=9, weight="bold")
        q.set(ylim=(-.2, 1.2), xlim=(-.4, 3.4)); bare(q); q.set_title(f"{t}: {n} crossings", color=INK if q is b else c); q.set_title(f"{n} crossings" if q is a else f"Nodes moved to the average: {n} crossings", color=INK if q is b else c)


@figure(1, 2, (7.6, 3.8))
def matrix_dense(a, b):
    r = rng(4); g = np.repeat(range(4), 12); P = np.where(g[:, None] == g, .8, .12); M = np.triu(r.random((48, 48)) < P, 1); M = M | M.T; G = nx.from_numpy_array(M)
    net(a, G, nx.spring_layout(G, seed=2), ORANGE, 40, .7); a.set_title("Dense graph as nodes and links: a hairball", color=ORANGE); a.set_title("Dense graph: a hairball", color=ORANGE)
    b.imshow(M, cmap=ListedColormap(["#eef5f7", BLUE])); bare(b); b.set_title("Matrix: four groups, no crossings")


# ---------- L12, L14 ----------
@figure(1, 1, (7.6, 3.6))
def bars3d(a):
    v = np.array([[5, 7, 9], [8, 4, 6], [6, 9, 3]]); a.axis("off"); a.set_in_layout(False)
    p = a.figure.add_axes([-.02, -.06, .52, 1], projection="3d"); q = a.figure.add_axes([.56, .14, .42, .68])
    for i in range(2, -1, -1):
        for j in range(3):
            p.bar3d(j, i, 0, .6, .5, v[i, j], color=[ORANGE, PURPLE, BLUE][i], shade=True)
    p.view_init(17, -68); p.set_xticks([.3, 1.3, 2.3], ["Q1", "Q2", "Q3"]); p.set_yticks([]); p.set_zticks([0, 5, 10])
    for i, c in enumerate((ORANGE, PURPLE, BLUE)):
        q.bar(np.arange(3) + (i - 1) * .27, v[i], .24, color=c); q.text(-.27 + i * .27, v[i, 0] + .2, "ABC"[i], ha="center", fontsize=9.5)
    q.set_xticks(range(3), ["Q1", "Q2", "Q3"]); q.set_yticks([0, 5, 10])
    a.figure.text(.02, .92, "3D: bars hide bars, sizes shrink", weight="bold", fontsize=11.5, color=ORANGE); a.figure.text(.56, .92, "2D: every value readable", weight="bold", fontsize=11.5)


@figure(1, 1, (7.6, 3.6))
def filter3d(a):
    a.axis("off"); a.set_in_layout(False); G = np.stack(np.meshgrid(*[np.linspace(0, 1, 11)] * 3), -1).reshape(-1, 3); t = 22 - 9 * np.exp(-((G - [.75, .3, .25]) ** 2).sum(1) / .03) - 7 * np.exp(-((G - [.2, .75, .7]) ** 2).sum(1) / .02)
    for x, full in ((.0, True), (.5, False)):
        p = a.figure.add_axes([x, -.02, .5, .92], projection="3d"); k = t < 19
        if full:
            p.scatter(*G[~k].T, c=ORANGE, s=42, alpha=1, depthshade=False, lw=0)
        else:
            p.scatter(*G[~k].T, c=ORANGE, s=8, alpha=.05, lw=0)
        p.scatter(*G[k].T, c=BLUE, s=42, depthshade=False, lw=0); p.set(xticks=[], yticks=[], zticks=[]); p.view_init(18, -55)
    a.figure.text(.02, .92, "Every value drawn: warm hides cold", weight="bold", fontsize=11.5, color=ORANGE); a.figure.text(.52, .92, "Warm values transparent", weight="bold", fontsize=11.5)


@figure(2, 4, (7.6, 4.2), width_ratios=[1.35, 1, 1, 1])
def trellis_income(*ax):
    r = rng(3); gs = ax[0].get_gridspec(); f = ax[0].figure; ax[0].remove(); ax[4].remove(); m = f.add_subplot(gs[:, 0])
    D = [r.normal(40, 6, 200), np.r_[r.normal(24, 4, 100), r.normal(56, 5, 100)], r.lognormal(3.5, .5, 200), r.normal(40, 14, 200), r.uniform(18, 62, 200), np.r_[r.normal(34, 4, 170), r.normal(75, 5, 30)]]
    m.bar(list("ABCDEF"), [d.mean() for d in D], .6, color=ORANGE); m.set_title("Means:\nall alike", color=ORANGE); m.set_yticks([0, 20, 40])
    for q, d, n in zip([*ax[1:4], *ax[5:8]], D, "ABCDEF"):
        q.hist(d, np.arange(0, 101, 6), color=BLUE, ec="white", lw=.5); q.set(xlim=(0, 100), ylim=(0, 100), yticks=[], xticks=[0, 50, 100]); q.set_title(n)
    ax[1].set_title("Trellis:\nA"); ax[2].set_title("\nB"); ax[3].set_title("\nC")


@figure()
def zigzag(a, b):
    r = rng(2); t = np.repeat(np.arange(12), 4); y = np.tile([115, 128, 142, 160], 12) + r.normal(0, 5, 48) + np.tile([0, 1, -1, .5], 12) * t
    o = np.lexsort((r.random(48), t)); a.plot(t[o], y[o], color=ORANGE, lw=1.4); a.set_title("One line: a zigzag that means nothing", color=ORANGE)
    for i, c in enumerate((BLUE, ORANGE, PURPLE, "#6b7a1f")):
        b.plot(t[i::4], y[i::4], color=c)
        b.text(11.2, y[i::4][-1], "ABCD"[i], va="center")
    b.set_title("One line per patient")
    for q in (a, b):
        q.set(xticks=[], xlabel="Time"); q.set_yticks([120, 160])
    a.set_ylabel("Blood pressure")


@figure()
def bursts(a, b):
    r = rng(5); t = np.sort(np.concatenate([s * 86400 + np.cumsum(r.exponential(40, n)) for s, n in ((3, 40), (75, 60), (190, 50), (320, 45))]))
    a.hist(t / 86400, 60, color=ORANGE); a.set_xlabel("Day of the year"); a.set_yticks([]); a.set_title("Histogram: four spikes, all empty", color=ORANGE); d = np.diff(t)
    b.loglog(d[:-1], d[1:], "o", ms=5, alpha=.55, mew=0, color=BLUE); k = [60, 86400, 86400 * 60]; l = ["1 min", "1 day", "60 days"]
    b.set_xticks(k, l); b.set_yticks(k, l); b.minorticks_off(); b.set(xlim=(.1, 3e7), ylim=(.1, 3e7), xlabel="Time since the previous error", ylabel="Time until the next"); b.set_title("Time map: bursts and long pauses")
    b.annotate("inside a burst", (150, 40), (2500, 3), fontsize=9.5, color=SOFT); b.annotate("last of a burst", (60, 7e6), (400, 4e6), fontsize=9.5, color=SOFT)


@figure(1, 3, (7.6, 3.3))
def isolines(a, b, c):
    r = rng(9); px, py = r.uniform(.05, .95, 14), r.uniform(.05, .95, 14); v = np.round(20 + 60 * px * py + 20 * (1 - py) + r.normal(0, 4, 14)); Z = grid(px, py, lambda d: (v / d**2).sum(-1) / (1 / d**2).sum(-1)); e = (0, 1, 0, 1)
    b.imshow(Z, origin="lower", extent=e, cmap="Blues"); c.contourf(Z, 5, extent=e, cmap="Blues"); c.contour(Z, 5, extent=e, colors="white", linewidths=1); c.set_aspect("equal"); a.set(xlim=(0, 1), ylim=(0, 1), aspect="equal")
    for x, y, t in zip(px, py, v):
        a.plot(x, y, "o", ms=5, color=BLUE); a.annotate(f"{t:.0f}", (x, y), (3, 3), textcoords="offset points", fontsize=8.5); b.plot(x, y, "o", ms=4, color=INK)
    a.set_title("1. Stations"); b.set_title("2. Interpolate"); c.set_title("3. Isolines"); bare(a, b, c); a.patch.set_facecolor("#eef5f7")


@figure()
def mosaic_few(a, b):
    n = ["brown", "blue", "green"]; w = [.5, .3, .2]; f = [.03, .02, .05]; x = 0
    for k, s, t in zip(n, w, f):
        a.add_patch(Rectangle((x, 0), s - .012, 1 - t - .012, color=PALE)); a.add_patch(Rectangle((x, 1 - t), s - .012, t, color=ORANGE)); a.text(x + s / 2, -.03, k, ha="center", va="top"); x += s
    a.set(xlim=(0, 1), ylim=(-.12, 1.02)); bare(a); a.set_title("Mosaic: the failures are thin slivers", color=ORANGE)
    b.barh(n[::-1], [100 * i for i in f[::-1]], color=BLUE, height=.55); b.set_xticks([0, 2, 4], ["0%", "2%", "4%"]); b.set_title("Only the share that failed"); b.set_xlabel("Eye color, students who failed")


@figure()
def stacked_two(a, b):
    y = ["2021", "2022", "2023", "2024"]; p, f = np.array([160, 172, 168, 185]), np.array([30, 24, 35, 21])
    a.bar(y, p, .55, color=BLUE); a.bar(y, f, .55, bottom=p + 2, color=ORANGE); a.set_title("Years are discrete: stacked bars"); a.text(0, 80, "passed", color="white", ha="center", fontsize=9.5); a.text(0, 200, "failed", ha="center", fontsize=9.5)
    x = np.linspace(0, 10, 90); d = 50 + 12 * np.sin(x) + 4 * np.sin(3 * x); l = 5 + 14 * np.exp(-((x - 6) ** 2) / .5); b.stackplot(x, d, l, colors=[BLUE, ORANGE]); b.set_title("Time is continuous: stacked areas"); b.text(1, 20, "delivered", color="white", fontsize=9.5); b.text(6, 72, "lost", ha="center", fontsize=9.5); b.set(xticks=[], xlabel="Time", ylim=(0, 82)); a.set_ylim(0, 225)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for n in sys.argv[1:] or FIGS:
        FIGS[n]()
