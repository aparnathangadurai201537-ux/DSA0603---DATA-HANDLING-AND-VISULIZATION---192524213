# DSA0603 - Assignment 1, Tasks 1-3 | Lakshana K | 192524433
# === SETUP ===
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import FuncFormatter, FixedLocator, NullLocator

df = pd.DataFrame({
    "market": [f"M{i}" for i in range(1, 11)],
    "crop": ["Vegetables", "Fruits", "Cereals", "Pulses", "Spices", "Flowers",
             "Vegetables", "Spices", "Fruits", "Cereals"],
    "arrivals": [52000, 18500, 7400, 2600, 950, 410, 120, 45, 3200, 0],
    "price": [1850, 3400, 2300, 6800, 12500, 9600, 2100, 15800, 4100, 2250],
    "grade": ["B", "A", "A", "B", "A", "C", "C", "B", "B", "C"]})

# Scales: one value -> one aesthetic (colour-blind-safe Okabe-Ito hues)
COLOURS = {"Vegetables": "#009E73", "Fruits": "#D55E00", "Pulses": "#0072B2",
           "Cereals": "#E69F00", "Spices": "#CC79A7", "Flowers": "#56B4E9"}
MARKERS = {"A": "o", "B": "s", "C": "^"}
plt.rcParams.update({"font.size": 8, "font.family": "DejaVu Sans"})

def cm_axes(W, H, left, bottom, w, h):
    """Figure of W x H cm holding an axis of exactly w x h cm."""
    fig = plt.figure(figsize=(W / 2.54, H / 2.54))
    return fig, fig.add_axes([left / W, bottom / H, w / W, h / H])

def legends(ax, **kw):
    crop = [Line2D([], [], marker="o", ls="", color=c, label=k) for k, c in COLOURS.items()]
    grade = [Line2D([], [], marker=m, ls="", mfc="white", mec="black", label=f"Grade {g}")
             for g, m in MARKERS.items()]
    ax.legend(handles=crop + grade, frameon=False, **kw)

# === TASK 2 ===
# Five variables: x = arrivals, y = price, colour = crop, shape = grade, label = market
W, H = 17, 9
fig = plt.figure(figsize=(W / 2.54, H / 2.54))
ax0 = fig.add_axes([1.7 / W, 1.3 / H, 1.0 / W, 7.2 / H])          # separate panel for zero
ax = fig.add_axes([3.0 / W, 1.3 / H, 10.2 / W, 7.2 / H], sharey=ax0)
for r in df.itertuples():
    a = ax0 if r.arrivals == 0 else ax
    a.scatter(r.arrivals, r.price, s=60, marker=MARKERS[r.grade],
              color=COLOURS[r.crop], edgecolor="black", linewidth=0.5)
    a.annotate(r.market, (r.arrivals, r.price), xytext=(4, 4), textcoords="offset points")
ax0.set_xlim(-1, 1); ax0.set_xticks([0]); ax0.set_ylim(0, 17500)
ax0.set_ylabel("Modal price (Rs per quintal)")
ax0.yaxis.set_major_formatter(FuncFormatter(lambda v, p: f"{v:,.0f}"))
ax.set_xscale("log"); ax.set_xlim(20, 100000)
ax.set_xlabel("Arrivals (tonnes, log scale)")
ax.xaxis.set_major_locator(FixedLocator([100, 1000, 10000, 100000]))
ax.xaxis.set_major_formatter(FuncFormatter(lambda v, p: f"{v:,.0f}"))
ax.tick_params(labelleft=False, left=False)
for a in (ax0, ax):
    a.grid(alpha=0.25)
legends(ax, loc="upper left", bbox_to_anchor=(1.01, 1))
fig.savefig("t2.png", dpi=220); plt.close(fig)

# === TASK 3 ===
L, vmax_price, vmax_arr, rmax = 15, 16000, 52000, 1.0
pos = lambda v: L * v / vmax_price
for m in ["M1", "M5", "M8"]:
    v = df.set_index("market").price[m]
    print(m, v, round(pos(v), 3), "cm")
print("price at 9 cm =", 9 / L * vmax_price)
radius = lambda v: rmax * (v / vmax_arr) ** 0.5          # area-true radius
for v in (2600, 950, 120):
    print(v, "t -> radius", round(radius(v), 4), "cm")
r_wrong = rmax * 2600 / vmax_arr
print("radius-proportional M4:", r_wrong, "too small by", (radius(2600) / r_wrong) ** 2)

PT_PER_CM = 72 / 2.54
def area_s(v):                       # s = (diameter in points)^2
    return (2 * radius(v) * PT_PER_CM) ** 2
# same s does not give the same inked area for every marker, so correct it
SHAPE_FIX = {"o": 1.0, "s": 3.14159 / 4, "^": 3.14159 / 2}

W, H = 17.4, 18.0
fig, ax = cm_axes(W, H, 1.8, 3.7, 15, 13.6)
for i, r in enumerate(df.itertuples()):
    if r.arrivals == 0:
        ax.scatter(r.price, i, marker="x", s=30, color="black")
        ax.annotate("0 t (no arrivals)", (r.price, i), xytext=(7, -3), textcoords="offset points")
    else:
        m = MARKERS[r.grade]
        ax.scatter(r.price, i, s=area_s(r.arrivals) * SHAPE_FIX[m], marker=m,
                   color=COLOURS[r.crop], edgecolor="black", linewidth=0.6, clip_on=False)
ax.set_xlim(0, 16000)
ax.set_xticks([0, 4000, 8000, 12000, 16000])
ax.xaxis.set_major_formatter(FuncFormatter(lambda v, p: f"{v:,.0f}"))
ax.set_yticks(range(10), df.market); ax.set_ylim(10, -1.3)
ax.set_xlabel("Modal price (Rs per quintal)"); ax.grid(alpha=0.25)
legends(ax, loc="upper center", bbox_to_anchor=(0.36, -0.07), ncol=3, fontsize=7)
for v, x in [(52000, 0.72), (10000, 0.83), (1000, 0.93)]:        # size guide
    fig.text(x, 0.3 / H, f"{v:,} t", ha="center", fontsize=7)
    fig.add_artist(Line2D([x], [1.75 / H], marker="o", ls="", mfc="none", mec="black",
                          ms=area_s(v) ** 0.5, transform=fig.transFigure))
fig.savefig("t3.png", dpi=220); plt.close(fig)
