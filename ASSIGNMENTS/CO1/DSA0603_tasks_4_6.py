# DSA0603 - Assignment 1, Tasks 4-6 | Lakshana K | 192524433
# === SETUP ===
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, FuncFormatter, NullLocator

plt.rcParams.update({"font.size": 8, "font.family": "DejaVu Sans"})
BLUE, ORANGE, GREY = "#0072B2", "#D55E00", "#999999"
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

def cm_axes(W, H, left, bottom, w, h):
    """Figure of W x H cm holding an axis of exactly w x h cm."""
    fig = plt.figure(figsize=(W / 2.54, H / 2.54))
    return fig, fig.add_axes([left / W, bottom / H, w / W, h / H])

# === TASK 4 ===
t = pd.DataFrame({"market": [f"K{i}" for i in range(1, 9)],
                  "y2024": [22, 35, 18, 41, 27, 15, 30, 24],
                  "y2025": [28, 31, 26, 44, 25, 21, 39, 24]})
t["change"] = (t.y2025 - t.y2024) / t.y2024 * 100
t["side"] = np.select([t.y2025 > t.y2024, t.y2025 < t.y2024], ["above", "below"], "on")
print(t.round(2)); print(t.side.value_counts())
side = (50 - 10) * 0.2                                   # panel side in cm
fig, ax = cm_axes(11, 10, 1.6, 1.4, side, side)
ax.plot([10, 50], [10, 50], color=GREY, ls="--")
style = {"above": ("^", BLUE), "below": ("v", ORANGE), "on": ("s", "black")}
for r in t.itertuples():
    m, c = style[r.side]
    ax.scatter(r.y2024, r.y2025, marker=m, color=c, s=35, zorder=3)
    ax.annotate(r.market, (r.y2024, r.y2025), xytext=(4, -8), textcoords="offset points")
ax.set_xlim(10, 50); ax.set_ylim(10, 50); ax.set_aspect("equal")
ax.set_xticks(range(10, 51, 10)); ax.set_yticks(range(10, 51, 10))
ax.set_xlabel("2024 price (Rs per kg)"); ax.set_ylabel("2025 price (Rs per kg)")
ax.text(12, 45, "Above line: price rose"); ax.text(29, 13, "Below line: price fell")
ax.grid(alpha=0.25)
fig.savefig("t4a.png", dpi=220); plt.close(fig)

onion = [34, 30, 26, 22, 21, 24, 29, 38, 52, 68, 61, 45]
dx = 12 / 11
for height in (4, 12):
    ang = np.degrees(np.arctan(np.diff(onion) * height / 60 / dx))
    i, j = ang.argmax(), ang.argmin()
    print(height, "cm:", months[i], months[i + 1], ang[i].round(2),
          "|", months[j], months[j + 1], ang[j].round(2))
    fig, ax = cm_axes(14.5, height + 1.9, 1.6, 1.2, 12, height)
    ax.plot(range(12), onion, marker="o", color=BLUE)
    ax.set_xlim(0, 11); ax.set_ylim(20, 80); ax.set_xticks(range(12), months)
    ax.set_yticks(range(20, 81, 20)); ax.set_ylabel("Onion price (Rs/kg)")
    ax.set_title(f"12 cm wide x {height} cm high", fontsize=8); ax.grid(alpha=0.25)
    fig.savefig(f"t4_{height}.png", dpi=220); plt.close(fig)

# === TASK 5 ===
a = pd.DataFrame({"market": [f"M{i}" for i in range(1, 11)],
    "arrivals": [52000, 18500, 7400, 2600, 950, 410, 120, 45, 3200, 0]})
nz = a.arrivals.where(a.arrivals > 0)
a["log10"] = np.log10(nz)
a["log_cm"] = 3 * (a["log10"] - 1)                       # 10 to 100 000 t on 12 cm
a["linear_cm"] = 12 * a.arrivals / 52000
a["sqrt_cm"] = 12 * np.sqrt(a.arrivals / 52000)
print(a.round(3))
for col in ("log_cm", "linear_cm", "sqrt_cm"):
    print(col, "markers in first 1 cm:", int((a[col] <= 1).sum()))

fig, ax = cm_axes(15, 8.2, 2.2, 1.3, 12, 6.4)
y = np.arange(10)
ax.scatter(a.arrivals[:9], y[:9], color=BLUE, s=35, zorder=3)
for i in range(9):
    ax.annotate(f"{a.arrivals[i]:,}", (a.arrivals[i], i), xytext=(6, -3),
                textcoords="offset points", fontsize=7)
ax.set_xscale("log"); ax.set_xlim(10, 100000)
ax.xaxis.set_major_locator(FixedLocator([10, 100, 1000, 10000, 100000]))
ax.xaxis.set_major_formatter(FuncFormatter(lambda v, p: f"{v:,.0f}"))
ax.xaxis.set_minor_formatter(FuncFormatter(lambda v, p: ""))
ax.set_yticks(y, a.market); ax.set_ylim(9.7, -0.7)
ax.text(12, 9, "0 t: no arrivals (cannot be placed on a log axis)", va="center", style="italic")
ax.set_xlabel("Arrivals (tonnes, log scale)"); ax.grid(alpha=0.25)
fig.savefig("t5.png", dpi=220); plt.close(fig)

# === TASK 6 ===
rain = np.array([25, 10, 15, 40, 60, 50, 70, 110, 120, 280, 350, 140])
theta = np.radians((np.arange(1, 13) - 0.5) * 30)
r10 = 6 * 280 / 350; th = theta[9]
print("Oct r, angle, x, y:", r10, np.degrees(th), r10 * np.sin(th), r10 * np.cos(th))
print("Nov/Aug area:", (350 / 110) ** 2, "value:", 350 / 110)

def polar(ax, angles, values, labels, width, colours):
    ax.set_theta_zero_location("N"); ax.set_theta_direction(-1)
    ax.bar(angles, values, width=width, color=colours, edgecolor="black", linewidth=0.5)
    ax.set_xticks(angles, labels)

cols = [ORANGE if m in ("Oct", "Nov") else BLUE for m in months]
fig = plt.figure(figsize=(17 / 2.54, 8.6 / 2.54))
for k, (vals, title, ticks) in enumerate([
        (6 * rain / 350, "Radius proportional to rainfall", [70, 210, 350]),
        (6 * np.sqrt(rain / 350), "Square-root radius (area-true)", [50, 150, 350])]):
    ax = fig.add_subplot(1, 2, k + 1, projection="polar")
    polar(ax, theta, vals, months, np.radians(30), cols)
    ax.set_ylim(0, 6)
    tr = [6 * v / 350 if k == 0 else 6 * np.sqrt(v / 350) for v in ticks]
    ax.set_yticks(tr, [f"{v} mm" for v in ticks], fontsize=6); ax.set_rlabel_position(105)
    ax.set_title(title, fontsize=8, pad=14)
fig.subplots_adjust(left=0.05, right=0.95, top=0.82, bottom=0.08, wspace=0.35)
fig.savefig("t6a.png", dpi=220); plt.close(fig)

dirs = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]
days = np.array([8, 22, 18, 9, 6, 12, 15, 10])
print("total", days.sum(), "N+NE+E", days[:3].sum())
fig = plt.figure(figsize=(9 / 2.54, 9 / 2.54))
ax = fig.add_subplot(projection="polar")
polar(ax, np.radians(np.arange(8) * 45), days, dirs, np.radians(40),
      [ORANGE if d == "NE" else BLUE for d in dirs])
ax.set_yticks([5, 10, 15, 20], ["5%", "10%", "15%", "20%"], fontsize=6)
ax.set_rlabel_position(200); ax.set_title("Wind rose: % of days (blowing from)", fontsize=8, pad=12)
fig.subplots_adjust(left=0.1, right=0.9, top=0.84, bottom=0.08)
fig.savefig("t6b.png", dpi=220); plt.close(fig)

fig, ax = cm_axes(16, 6, 1.6, 0.9, 13.8, 4.4)
ax.bar(months, rain, color=cols, edgecolor="black", linewidth=0.5)
for i, v in enumerate(rain):
    ax.text(i, v + 5, str(v), ha="center", fontsize=7)
ax.set_ylim(0, 390); ax.set_ylabel("Rainfall (mm)")
ax.set_title("Same data in Cartesian coordinates", fontsize=8)
fig.savefig("t6c.png", dpi=220); plt.close(fig)
