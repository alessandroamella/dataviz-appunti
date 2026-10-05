"""Black-hat visualizations: make ~1 °C of warming look like a cooling trend.

No value is altered; time always runs forward. Two variants:

  splice   -- each city starts at its raw 1930 value (a hot spike) and then
              switches to the smooth 10-yr moving average, which never gets
              back up to that spike. A dashed line joins 1930 to 2013.
  inverted -- mean of the four cities' 10-yr MA with the y-axis flipped and the
              area under the line filled (Reuters "Gun deaths in Florida" trick):
              the hill shrinks as temperatures rise.

usage: python3 blackhat.py            -> blackhat_splice.* and blackhat_inverted.*
"""

import csv
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).parent
CITIES = {
    "dallas": "Dallas",
    "okc": "Oklahoma City",
    "denver": "Denver",
    "seattle": "Seattle",
}
SPIKE = 1930  # raw value above every later MA value, in all four cities
INV_START, INV_RAW_UNTIL = 1925, 1939  # inverted: zigzag, then smooth
STACKED_YEAR_DIGITS = False  # ugly: year labels as 1/8/5/0, one under the other
INK, MUTED, FAINT, BLUE, RED = "#222", "#666", "#d0d0d0", "#1f4e79", "#c0392b"

data = {}
for key in CITIES:
    rows = list(csv.DictReader(open(HERE / f"{key}_avgtemp.csv")))
    data[key] = {
        "year": np.array([int(r["year"]) for r in rows]),
        "raw": np.array([float(r["avg_temp"]) for r in rows]),
        "ma": np.array([float(r["10y_ma"]) for r in rows]),
    }
YEARS = data["dallas"]["year"]

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11})


def clean(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.grid(axis="y", color="#e5e5e5")
    ax.set_axisbelow(True)


def figure(title, footnote):
    fig = plt.figure(figsize=(13, 7.2), facecolor="white")
    fig.text(0.05, 0.92, title, fontsize=26, weight="bold", color="#111")
    fig.text(0.05, 0.03, footnote, fontsize=7, color="#aaa")
    return fig


def splice():
    fig = figure(
        f"U.S. cities have been cooling since {SPIKE}",
        f"Data: annual mean temperatures. {SPIKE}: annual mean; "
        f"{SPIKE + 1}–2013: 10-year moving average.",
    )
    gs = fig.add_gridspec(
        2, 2, left=0.06, right=0.97, top=0.82, bottom=0.1, wspace=0.15, hspace=0.4
    )
    keep = YEARS >= SPIKE
    yrs = YEARS[keep]
    for i, key in enumerate(CITIES):
        ax = fig.add_subplot(gs[i // 2, i % 2])
        d = data[key]
        s = np.where(yrs == SPIKE, d["raw"][keep], d["ma"][keep])
        ax.plot(yrs, s, color=BLUE, lw=2)
        ax.plot([yrs[0], yrs[-1]], [s[0], s[-1]], color=RED, lw=1.2, ls="--")
        ax.plot([yrs[0], yrs[-1]], [s[0], s[-1]], "o", color=RED, ms=5)
        ax.text(
            0.98,
            0.92,
            f"{s[-1] - s[0]:+.1f} °C",
            transform=ax.transAxes,
            ha="right",
            va="top",
            fontsize=15,
            weight="bold",
            color=RED,
        )
        ax.set_ylim(s.min() - 0.2, s[0] + 0.2)
        ax.set_xlim(SPIKE - 1, 2014)
        ax.set_title(CITIES[key], loc="left", fontsize=12, weight="bold", color=INK)
        if i % 2 == 0:
            ax.set_ylabel("°C", color=MUTED)
        clean(ax)
    return fig


def inverted():
    raw = np.mean([data[k]["raw"] for k in CITIES], axis=0)
    ma = np.mean([data[k]["ma"] for k in CITIES], axis=0)
    keep = YEARS >= INV_START
    yrs = YEARS[keep]
    s = np.where(YEARS <= INV_RAW_UNTIL, raw, ma)[keep]  # spiky, then smooth
    fig = figure(
        "U.S. temperatures in cities since the 1930s",
        f"Data: mean of Dallas, Denver, Oklahoma City and Seattle. "
        f"{INV_START}–{INV_RAW_UNTIL}: annual mean; "
        f"{INV_RAW_UNTIL + 1}–2013: 10-year moving average.",
    )
    ax = fig.add_axes([0.07, 0.1, 0.9, 0.72])
    lo, hi = 11.6, 14.3
    ax.fill_between(yrs, s, hi, color=BLUE, lw=0)
    ax.plot(yrs, s, color=BLUE, lw=2)
    ax.set_ylim(hi, lo)  # the lie: warmer is lower
    ax.set_xlim(INV_START, 2013)
    ax.set_yticks(np.arange(12.0, 14.1, 0.5))
    ax.tick_params(axis="y", colors=FAINT, labelsize=9)  # hide the flip
    ax.spines["left"].set_color(FAINT)
    ax.set_ylabel("°C", color=FAINT)
    clean(ax)
    return fig


def stripes():
    """Warming stripes with the colour scale the wrong way round: blue = warm,
    red = cold. The legend says so truthfully; the eye reads red -> blue as
    hot -> cold. The title makes no claim at all."""
    fig = plt.figure(figsize=(13, 6.2), facecolor="white")
    fig.text(
        0.05,
        0.92,
        "Annual mean temperature, 1850–2013",
        fontsize=18,
        weight="bold",
        color="#111",
    )
    fig.text(
        0.05,
        0.875,
        "Deviation from each city's 1850–2013 average, " "10-year moving average",
        fontsize=11,
        color=MUTED,
    )
    order = ["seattle", "denver", "okc", "dallas"]
    anom = np.array([data[k]["ma"] - data[k]["ma"].mean() for k in order])
    ax = fig.add_axes([0.14, 0.2, 0.83, 0.62])
    im = ax.imshow(
        anom,
        aspect="auto",
        cmap="RdBu",
        vmin=-0.9,
        vmax=0.9,
        extent=[1850, 2014, len(order), 0],
        interpolation="nearest",
    )
    ax.set_yticks(np.arange(len(order)) + 0.5)
    ax.set_yticklabels([CITIES[k] for k in order], fontsize=12)
    ax.set_xticks(range(1850, 2014, 20))
    ax.tick_params(length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    cax = fig.add_axes([0.62, 0.08, 0.35, 0.025])
    cb = fig.colorbar(
        im, cax=cax, orientation="horizontal", ticks=[-0.9, -0.45, 0, 0.45, 0.9]
    )
    cb.ax.set_xticklabels(["−0.9", "−0.45", "0", "+0.45", "+0.9 °C"])
    cb.ax.tick_params(labelsize=8, colors=MUTED, length=0)
    cb.outline.set_visible(False)
    fig.text(
        0.05,
        0.075,
        "Data: annual mean temperatures, 1850–2013.",
        fontsize=7,
        color="#aaa",
    )
    return fig


def ugly():
    """Ugliest-chart entry, played straight: a well-meaning government office
    chart in Excel-2003 style. 3D columns, default palette, grey plot area,
    hand-picked unevenly spaced years on a categorical axis, a value on every
    bar, a pie of "share of temperature", bureaucratic caption with a typo.
    Real avg_temp values only."""
    from matplotlib.patches import Polygon, Rectangle

    plt.rcParams["font.family"] = "Liberation Sans"
    years = [1850, 1900, 1950, 1975, 2000, 2013]  # "key years", uneven gaps
    keys = ["dallas", "denver", "okc", "seattle"]
    xl = {
        "dallas": "Dallas",
        "denver": "Denver",
        "okc": "Oklahoma City",
        "seattle": "Seattle",
    }
    xls = ["#9999ff", "#993366", "#ffffcc", "#4d6b2a"]  # Seattle: red-green trap vs Denver

    def shade(hexcol, f):
        c = np.array([int(hexcol[i : i + 2], 16) for i in (1, 3, 5)]) / 255
        return tuple(c * f)

    fig = plt.figure(figsize=(13, 8), facecolor="white")
    fig.patches.append(
        Rectangle(
            (0.01, 0.01),
            0.98,
            0.98,
            fill=False,
            lw=1.5,
            ec="black",
            transform=fig.transFigure,
        )
    )
    # fig.text(0.5, 0.955, "DEPARTMENT OF REGIONAL CLIMATE & ENVIRONMENTAL "
    #          "AFFAIRS", ha="center", fontsize=10, weight="bold",
    #          color="#333399", family="Liberation Serif")
    # fig.text(0.5, 0.925, "Annual Monitoring Report 2014 – Section 3: "
    #          "Temperature Trend's", ha="center", fontsize=9, style="italic",
    #          color="#333399", family="Liberation Serif")
    fig.text(
        0.5,
        0.875,
        "Avarage Yearly Temperature in " "Selected Cities (1850 - 2013)",
        ha="center",
        fontsize=15,
        weight="bold",
    )

    # --- 3D clustered columns ------------------------------------------
    ax = fig.add_axes([0.07, 0.14, 0.6, 0.68])
    # crushed-JPEG stock "climate change" photo, stretched to fill the plot
    # bg = plt.imread(HERE / "cityclimate_bad.jpg")
    bg = plt.imread(HERE / "polarbear_bad.jpg")
    bw, gap, dx, dy = 0.18, 0.28, 0.07, 0.9  # bar width, group gap, 3D offset
    for gi, yr in enumerate(years):
        for ci, k in enumerate(keys):
            v = data[k]["raw"][YEARS == yr][0]
            x0 = gi * (4 * bw + gap) + ci * bw
            col = xls[ci]
            ax.add_patch(Rectangle((x0, 0), bw, v, fc=col, ec="black", lw=0.6))
            ax.add_patch(
                Polygon(
                    [(x0, v), (x0 + dx, v + dy), (x0 + bw + dx, v + dy), (x0 + bw, v)],
                    fc=shade(col, 0.85),
                    ec="black",
                    lw=0.6,
                )
            )
            ax.add_patch(
                Polygon(
                    [
                        (x0 + bw, 0),
                        (x0 + bw + dx, dy),
                        (x0 + bw + dx, v + dy),
                        (x0 + bw, v),
                    ],
                    fc=shade(col, 0.6),
                    ec="black",
                    lw=0.6,
                )
            )
            ax.text(
                x0 + bw / 2,
                v + dy + 0.3,
                f"{v:.2f}",
                ha="center",
                fontsize=7.5,
                rotation=90,
                va="bottom",
            )
    centers = [gi * (4 * bw + gap) + 2 * bw for gi in range(len(years))]
    ax.set_xticks(centers)
    sep = "\n" if STACKED_YEAR_DIGITS else ""
    ax.set_xticklabels([sep.join(str(y)) for y in years], fontsize=10,
                       linespacing=0.9)
    ax.set_xlim(-0.15, centers[-1] + 2 * bw + 0.2)
    ax.set_ylim(0, 25)
    ax.imshow(bg, extent=[*ax.get_xlim(), 0, 25], aspect="auto", zorder=0)
    ax.set_yticks(range(0, 26, 5))
    ax.yaxis.set_major_formatter(plt.FormatStrFormatter("%.1f"))
    ax.grid(axis="y", color="black", lw=0.8)
    ax.set_axisbelow(True)
    ax.set_ylabel("Temperature (Degrees)", fontsize=11, weight="bold")
    ax.set_xlabel("Year", fontsize=12, family="Liberation Serif")
    for sp in ax.spines.values():
        sp.set_color("black")
    handles = [Rectangle((0, 0), 1, 1, fc=c, ec="black") for c in xls]
    leg = ax.legend(
        handles,
        [xl[k] for k in keys],
        loc="center left",
        bbox_to_anchor=(1.01, 0.12),
        frameon=True,
        edgecolor="black",
        fancybox=False,
        fontsize=9,
    )
    leg.get_texts()[2].set_fontfamily("Comic Neue")  # just Oklahoma City

    # --- pie: "share" of 2013 temperature ------------------------------
    px = fig.add_axes([0.72, 0.42, 0.25, 0.38])
    vals = [data[k]["raw"][YEARS == 2013][0] for k in keys]
    px.pie(
        vals,
        colors=xls,
        autopct="%1.1f%%",
        startangle=90,
        shadow=True,
        wedgeprops={"edgecolor": "black", "lw": 0.6},
        textprops={"fontsize": 8},
    )
    px.set_title("Share of Temperature by City\n(2013)", fontsize=10, weight="bold")

    # fig.text(
    #     0.07,
    #     0.045,
    #     "Source: Internal data. Figures may not add up "
    #     "due to rounding. PRELIMINARY – NOT FOR DISTRIBUTION",
    #     fontsize=8,
    #     style="italic",
    # )
    plt.rcParams["font.family"] = "DejaVu Sans"
    return fig


def ugly2():
    """Second version of the ugly chart (ugly() is kept as it was). Changes:
    - in each year group the cities are sorted by their change since the
      previous shown year (biggest increase first), so the order is different
      in every group;
    - bar width also grows/shrinks with that change;
    - 20th-century years abbreviated ('00, '50, '75), the others in full;
    - y-axis: the top band looks like 20-25 but is labelled 20-21, i.e. the
      last degree is stretched 5x ("to enhance it");
    - the Oklahoma City legend swatch is slightly more orange than its bars;
    - "Temperature (degrees)" in lowercase.
    Real avg_temp values only."""
    from matplotlib.patches import Polygon, Rectangle

    plt.rcParams["font.family"] = "Liberation Sans"
    years = [1850, 1900, 1950, 1975, 2000, 2013]  # "key years", uneven gaps
    keys = ["dallas", "denver", "okc", "seattle"]
    xl = {
        "dallas": "Dallas",
        "denver": "Denver",
        "okc": "Oklahoma City",
        "seattle": "Seattle",
    }
    xls = ["#5a90bd", "#993366", "#ffffcc", "#4d6b2a"]  # Dallas ~ the photo's blue; Seattle: red-green trap vs Denver
    leg_cols = ["#5a90bd", "#993366", "#ffdc9a", "#4d6b2a"]  # OKC: orange, not the bars' cream
    col_of = dict(zip(keys, xls))
    val = {k: {y: data[k]["raw"][YEARS == y][0] for y in years} for k in keys}

    STRETCH_FROM, STRETCH = 20, 5  # above 20, one degree takes five

    def vis(v):  # value -> drawn height
        return v if v <= STRETCH_FROM else STRETCH_FROM + (v - STRETCH_FROM) * STRETCH

    def shade(hexcol, f):
        c = np.array([int(hexcol[i : i + 2], 16) for i in (1, 3, 5)]) / 255
        return tuple(c * f)

    fig = plt.figure(figsize=(13, 8), facecolor="white")
    fig.patches.append(
        Rectangle(
            (0.01, 0.01),
            0.98,
            0.98,
            fill=False,
            lw=1.5,
            ec="black",
            transform=fig.transFigure,
        )
    )
    fig.text(
        0.5,
        0.875,
        "Avarage Yearly Temperature in " "Selected Cities (1850 - 2013)",
        ha="center",
        fontsize=15,
        weight="bold",
    )

    # --- 3D clustered columns ------------------------------------------
    ax = fig.add_axes([0.07, 0.14, 0.6, 0.68])
    bg = plt.imread(HERE / "polarbear_bad.jpg")
    bw, gap, dx, dy = 0.18, 0.28, 0.07, 0.9  # bar width, group gap, 3D offset
    x = 0.0
    centers = []
    for gi, yr in enumerate(years):
        prev = years[gi - 1] if gi else None
        delta = {k: val[k][yr] - val[k][prev] if prev else 0.0 for k in keys}
        order = sorted(keys, key=lambda k: -delta[k]) if prev else keys
        start = x
        for k in order:
            v, h = val[k][yr], vis(val[k][yr])
            w = bw * float(np.clip(1 + 0.35 * delta[k], 0.45, 1.8))
            col = col_of[k]
            ax.add_patch(Rectangle((x, 0), w, h, fc=col, ec="black", lw=0.6))
            ax.add_patch(
                Polygon(
                    [(x, h), (x + dx, h + dy), (x + w + dx, h + dy), (x + w, h)],
                    fc=shade(col, 0.85),
                    ec="black",
                    lw=0.6,
                )
            )
            ax.add_patch(
                Polygon(
                    [(x + w, 0), (x + w + dx, dy), (x + w + dx, h + dy), (x + w, h)],
                    fc=shade(col, 0.6),
                    ec="black",
                    lw=0.6,
                )
            )
            ax.text(
                x + w / 2,
                h + dy + 0.3,
                f"{v:.2f}",
                ha="center",
                fontsize=7.5,
                rotation=90,
                va="bottom",
            )
            x += w
        centers.append((start + x) / 2)
        x += gap
    # barely visible Excel-style trendline: mean of the four cities, fitted on
    # the category index 0..5 (not on the real years)
    means = [np.mean([vis(val[k][y]) for k in keys]) for y in years]
    slope, icpt = np.polyfit(range(len(years)), means, 1)
    from matplotlib.collections import LineCollection
    from matplotlib.colors import LinearSegmentedColormap

    tx = np.linspace(centers[0], centers[-1], 200)
    ty = icpt + slope * (tx - centers[0]) / (centers[-1] - centers[0]) * (len(years) - 1)
    pts = np.column_stack([tx, ty]).reshape(-1, 1, 2)
    trend = LineCollection(
        np.concatenate([pts[:-1], pts[1:]], axis=1),
        cmap=LinearSegmentedColormap.from_list("bluered", ["#3355ff", "#ff2222"]),
        lw=2.3, alpha=0.6, zorder=0.8,  # behind the bars, above the photo
    )
    trend.set_array(np.linspace(0, 1, len(tx) - 1))  # blue at the start, red at the end
    ax.add_collection(trend)
    ax.set_xticks(centers)
    ax.set_xticklabels(
        [f"'{str(y)[2:]}" if 1900 < y < 2000 else str(y) for y in years],
        fontsize=10,
    )
    ax.set_xlim(-0.15, x - gap + 0.2)
    ax.set_ylim(0, 25)
    ax.imshow(bg, extent=[*ax.get_xlim(), 0, 25], aspect="auto", zorder=0)
    ax.set_yticks(range(0, 26, 5))
    ax.set_yticklabels(["0.0", "", "10.0", "15.0", "20.0°C", "21.0°C"])  # no 5.0; unit only on the top two
    ax.get_yticklabels()[-1].set_fontweight("bold")  # only the stretched "21.0"
    ax.grid(axis="y", color="black", lw=0.8)
    ax.set_axisbelow(True)
    ax.set_ylabel("Temperature (degrees)", fontsize=11, weight="bold")
    ax.set_xlabel("Year", fontsize=12, family="Liberation Serif")
    for sp in ax.spines.values():
        sp.set_color("black")
    handles = [Rectangle((0, 0), 1, 1, fc=c, ec="black") for c in leg_cols]
    leg = ax.legend(
        handles,
        [xl[k] for k in keys],
        loc="center left",
        bbox_to_anchor=(1.01, 0.12),
        frameon=True,
        edgecolor="black",
        fancybox=False,
        fontsize=9,
    )
    leg.get_texts()[2].set_fontfamily("Comic Neue")  # just Oklahoma City

    # --- pie: "share" of 2013 temperature ------------------------------
    px = fig.add_axes([0.72, 0.42, 0.25, 0.38])
    _, _, pct = px.pie(
        [val[k][2013] for k in keys],
        colors=leg_cols,  # pie follows the legend, so OKC is orange here too
        autopct="%1.1f%%",
        startangle=90,
        shadow=True,
        wedgeprops={"edgecolor": "black", "lw": 0.6},
        textprops={"fontsize": 8},
    )
    pct[2].set_color("white")  # OKC percentage: white on pale orange
    px.set_title("Share of Temperature by City\n(2013)", fontsize=10, weight="bold")
    plt.rcParams["font.family"] = "DejaVu Sans"
    return fig


for name, make in (
    ("splice", splice),
    ("inverted", inverted),
    ("stripes", stripes),
    ("ugly", ugly),
    ("ugly2", ugly2),
):
    fig = make()
    for ext in ("png", "svg"):
        fig.savefig(HERE / f"blackhat_{name}.{ext}", dpi=200)
    plt.close(fig)
    print(f"saved blackhat_{name}.png / .svg")
