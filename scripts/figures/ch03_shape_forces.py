"""Generate the shape and intermolecular-force diagrams for chapter 3.

Run with: .venv/Scripts/python.exe scripts/figures/ch03_shape_forces.py
Outputs committed to content/part1-foundations/figures/:
  molecular-shapes.svg  CH4 -> NH3 -> H2O: lone pairs take corners, angle shrinks
  hbond-network.svg     water molecules linked by hydrogen bonds
  soap-micelle.svg      an amphipathic molecule and a micelle around grease
"""

import math
from pathlib import Path

import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.patches import Circle, Ellipse, FancyArrowPatch

OUT = Path(__file__).resolve().parents[2] / "content" / "part1-foundations" / "figures"
OUT.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="white", font="DejaVu Sans")

INK = "#0f172a"
FAINT = "#94a3b8"
MUTED = "#475569"
BLUE = "#2563eb"
AMBER = "#f59e0b"
RED = "#dc2626"

# ------------------------------------------------------------- molecular shapes


def draw_center(ax, sym, colour="#e2e8f0"):
    ax.add_patch(Circle((0, 0), 0.30, facecolor=colour, edgecolor=FAINT,
                        linewidth=1.0, zorder=3))
    ax.text(0, 0, sym, ha="center", va="center", fontsize=12,
            fontweight="bold", color=INK, zorder=4)


def draw_h(ax, x, y):
    ax.add_patch(Circle((x, y), 0.20, facecolor="white", edgecolor=FAINT,
                        linewidth=1.0, zorder=3))
    ax.text(x, y, "H", ha="center", va="center", fontsize=9,
            fontweight="bold", color=MUTED, zorder=4)


def bond(ax, x, y):
    ax.plot([0, x], [0, y], color=FAINT, linewidth=1.6, zorder=1)


def lone_pair(ax, angle_deg, dist=0.62):
    a = math.radians(angle_deg)
    x, y = dist * math.cos(a), dist * math.sin(a)
    e = Ellipse((x, y), 0.46, 0.28, angle=angle_deg, facecolor="#bfdbfe",
                edgecolor=BLUE, linewidth=0.9, alpha=0.85, zorder=2)
    ax.add_patch(e)
    for off in (-0.07, 0.07):
        ax.plot(x + off * math.cos(a + math.pi / 2),
                y + off * math.sin(a + math.pi / 2),
                "o", markersize=3.4, color=BLUE, zorder=3)


fig, axes = plt.subplots(1, 4, figsize=(9.6, 3.1))

# methane: four bonds, drawn as a flat projection
ax = axes[0]
for ang in (90, 210, 330):
    bond(ax, 0.85 * math.cos(math.radians(ang)), 0.85 * math.sin(math.radians(ang)))
    draw_h(ax, 1.05 * math.cos(math.radians(ang)), 1.05 * math.sin(math.radians(ang)))
bond(ax, 0.5, -0.12)
draw_h(ax, 0.68, -0.16)
draw_center(ax, "C")
ax.text(0, -1.62, "methane CH₄\nfour bonds, no lone pairs\n109.5°", ha="center",
        va="top", fontsize=9, color=MUTED)

# ammonia: three bonds, one lone pair
ax = axes[1]
for ang in (210, 330, 270):
    bond(ax, 0.85 * math.cos(math.radians(ang)), 0.85 * math.sin(math.radians(ang)))
    draw_h(ax, 1.05 * math.cos(math.radians(ang)), 1.05 * math.sin(math.radians(ang)))
lone_pair(ax, 90)
draw_center(ax, "N", "#e9d5ff")
ax.text(0, -1.62, "ammonia NH₃\none corner is a lone pair\n107°", ha="center",
        va="top", fontsize=9, color=MUTED)

# water: two bonds, two lone pairs
ax = axes[2]
for ang in (230, 310):
    bond(ax, 0.85 * math.cos(math.radians(ang)), 0.85 * math.sin(math.radians(ang)))
    draw_h(ax, 1.05 * math.cos(math.radians(ang)), 1.05 * math.sin(math.radians(ang)))
lone_pair(ax, 60)
lone_pair(ax, 120)
draw_center(ax, "O", "#fecaca")
ax.text(0, -1.62, "water H₂O\ntwo corners are lone pairs\n104.5°", ha="center",
        va="top", fontsize=9, color=MUTED)

# carbon dioxide: linear, no lone pairs on carbon
ax = axes[3]
for sgn in (-1, 1):
    ax.plot([0.3 * sgn, 0.75 * sgn], [0.05, 0.05], color=FAINT, linewidth=1.6)
    ax.plot([0.3 * sgn, 0.75 * sgn], [-0.05, -0.05], color=FAINT, linewidth=1.6)
    ax.add_patch(Circle((1.0 * sgn, 0), 0.26, facecolor="#fecaca",
                        edgecolor=FAINT, linewidth=1.0, zorder=3))
    ax.text(1.0 * sgn, 0, "O", ha="center", va="center", fontsize=10,
            fontweight="bold", color=INK, zorder=4)
draw_center(ax, "C")
ax.text(0, -1.62, "carbon dioxide CO₂\ndouble bonds, opposite sides\n180°",
        ha="center", va="top", fontsize=9, color=MUTED)

for ax in axes:
    ax.set_xlim(-1.8, 1.8)
    ax.set_ylim(-2.75, 1.75)
    ax.set_aspect("equal")
    ax.axis("off")

fig.tight_layout()
fig.savefig(OUT / "molecular-shapes.svg", bbox_inches="tight")
plt.close(fig)
print("wrote molecular-shapes.svg")

# --------------------------------------------------------------- hbond network


def draw_water(ax, cx, cy, rot_deg):
    """Bent water molecule centred on O, rotated by rot_deg."""
    rot = math.radians(rot_deg)
    hs = []
    for ang in (math.radians(-52.25), math.radians(52.25)):
        a = rot + ang
        x, y = cx + 0.52 * math.cos(a), cy + 0.52 * math.sin(a)
        ax.plot([cx, x], [cy, y], color=FAINT, linewidth=1.4, zorder=2)
        ax.add_patch(Circle((x, y), 0.155, facecolor="white", edgecolor=FAINT,
                            linewidth=0.9, zorder=3))
        ax.text(x, y, "H", ha="center", va="center", fontsize=6.5, color=MUTED,
                zorder=4)
        hs.append((x, y))
    ax.add_patch(Circle((cx, cy), 0.24, facecolor="#fecaca", edgecolor=RED,
                        linewidth=0.9, zorder=3))
    ax.text(cx, cy, "O", ha="center", va="center", fontsize=8.5,
            fontweight="bold", color=INK, zorder=4)
    return hs


fig, ax = plt.subplots(figsize=(6.6, 4.6))

# central molecule pointing its H's up-right and down-right
centre_h = draw_water(ax, 0, 0, 0)
neighbours = [
    (2.0, 1.3, 165),
    (2.0, -1.3, -170),
    (-1.9, 1.2, -15),
    (-1.9, -1.3, 15),
]
n_hs = [draw_water(ax, x, y, r) for x, y, r in neighbours]

# hydrogen bonds: dashed, from central H's to right neighbours' O, and from
# left neighbours' H's to central O
for (hx, hy), (nx, ny, _r) in zip(centre_h, [neighbours[1], neighbours[0]]):
    ax.plot([hx, nx - 0.28], [hy, ny + (0.1 if ny > 0 else -0.1)], "--",
            color=BLUE, linewidth=1.3, zorder=1)
for hs, side in zip(n_hs[2:], (1, -1)):
    hx, hy = max(hs, key=lambda p: p[0])
    ax.plot([hx, -0.26], [hy, side * 0.08], "--", color=BLUE, linewidth=1.3,
            zorder=1)

ax.text(0.15, -2.6,
        "dashed lines: hydrogen bonds — δ+ hydrogen reaching for a lone pair on a neighbouring oxygen",
        ha="center", fontsize=8.8, color=MUTED)

ax.set_xlim(-3.3, 3.5)
ax.set_ylim(-3.0, 2.4)
ax.set_aspect("equal")
ax.axis("off")
fig.tight_layout()
fig.savefig(OUT / "hbond-network.svg", bbox_inches="tight")
plt.close(fig)
print("wrote hbond-network.svg")

# ---------------------------------------------------------------- soap micelle


def draw_soap(ax, hx, hy, angle_deg, scale=1.0):
    """One soap molecule: amber head at (hx, hy), zigzag tail pointing along angle."""
    a = math.radians(angle_deg)
    seg = 0.22 * scale
    px, py = hx, hy
    pts_x, pts_y = [px], [py]
    for i in range(6):
        wob = math.radians(28 if i % 2 == 0 else -28)
        px += seg * math.cos(a + wob)
        py += seg * math.sin(a + wob)
        pts_x.append(px)
        pts_y.append(py)
    ax.plot(pts_x, pts_y, color=MUTED, linewidth=1.5, zorder=2,
            solid_capstyle="round")
    ax.add_patch(Circle((hx, hy), 0.16 * scale, facecolor=AMBER,
                        edgecolor="#b45309", linewidth=0.9, zorder=3))


fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.8, 3.6), width_ratios=[1, 1.25])

# left: a single soap molecule, labelled
draw_soap(ax1, -0.8, 0, 0, scale=1.6)
ax1.annotate("charged head\n(loves water)", xy=(-0.8, 0.05), xytext=(-0.8, 1.15),
             ha="center", fontsize=9, color="#b45309",
             arrowprops={"arrowstyle": "-", "color": FAINT, "linewidth": 0.8})
ax1.annotate("C–H tail\n(no charges anywhere)", xy=(0.9, -0.15),
             xytext=(0.9, -1.3), ha="center", fontsize=9, color=MUTED,
             arrowprops={"arrowstyle": "-", "color": FAINT, "linewidth": 0.8})
ax1.set_xlim(-2.0, 2.4)
ax1.set_ylim(-1.9, 1.7)
ax1.set_aspect("equal")
ax1.axis("off")
ax1.set_title("one soap molecule", fontsize=10, color=INK)

# right: micelle around grease
ax2.add_patch(Circle((0, 0), 0.55, facecolor="#d6d3d1", edgecolor="#a8a29e",
                     linewidth=1.0, zorder=1))
ax2.text(0, 0, "grease", ha="center", va="center", fontsize=9, color=MUTED,
         zorder=2)
n = 14
for i in range(n):
    a = 2 * math.pi * i / n
    hx, hy = 1.75 * math.cos(a), 1.75 * math.sin(a)
    draw_soap(ax2, hx, hy, math.degrees(a) + 180, scale=1.0)
ax2.text(0, -2.45, "tails bury themselves in the grease; heads face the water —\nthe droplet rinses away",
         ha="center", fontsize=9, color=MUTED)
ax2.set_xlim(-2.7, 2.7)
ax2.set_ylim(-3.0, 2.4)
ax2.set_aspect("equal")
ax2.axis("off")
ax2.set_title("soap surrounding grease (a micelle)", fontsize=10, color=INK)

fig.tight_layout()
fig.savefig(OUT / "soap-micelle.svg", bbox_inches="tight")
plt.close(fig)
print("wrote soap-micelle.svg")
