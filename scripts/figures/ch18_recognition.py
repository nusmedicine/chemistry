"""Generate the chapter 18 molecular-recognition figures.

Run with: .venv/Scripts/python.exe scripts/figures/ch18_recognition.py
Outputs committed to content/part3-bridge/figures/:
  folding-forces.svg   a folded chain: buried grey core, charged/polar surface
  base-pairing.svg     A:T and G:C as complementary edges, 2 vs 3 dashed bonds
  bilayer-receptor.svg a bilayer with a channel and a receptor set into it
  binding-curve.svg    fraction of sites occupied vs ligand concentration

The DNA duplex for the 3D widget (interactive/public/structures/
dna-duplex.pdb) is PDB 1BNA from RCSB, waters stripped, fetched once and
committed per the local-structures policy.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Rectangle

FIGS = Path(__file__).resolve().parents[2] / "content" / "part3-bridge" / "figures"
FIGS.mkdir(parents=True, exist_ok=True)

AMBER = "#f59e0b"
BLUE = "#3b82f6"
GREY = "#94a3b8"
DARK = "#475569"
RED = "#dc2626"
INK = "#334155"
MUTED = "#64748b"

sns.set_theme(style="white", font="DejaVu Sans")


# ------------------------------------------------------------ folding forces
# A folded chain: points alternate between a buried core and the surface.
angles = np.linspace(0, 2 * np.pi, 13)[:-1]
pts = []
kinds = []  # h = hydrophobic (core), p = polar, plus/minus = charged
seq = ["p", "h", "+", "-", "p", "h", "p", "h", "p", "h", "p", "h"]
for a, k in zip(angles, seq):
    r = 0.45 if k == "h" else 1.0
    pts.append((r * np.cos(a), r * np.sin(a)))
    kinds.append(k)

fig, ax = plt.subplots(figsize=(6.8, 5.2))
ax.add_patch(Circle((0, 0), 0.62, fc="#e2e8f0", ec="none", zorder=0))
xs, ys = zip(*(pts + [pts[0]]))
ax.plot(xs, ys, color=INK, lw=1.4, zorder=1)
COLOURS = {"h": GREY, "p": BLUE, "+": AMBER, "-": RED}
for (x, y), k in zip(pts, kinds):
    ax.add_patch(Circle((x, y), 0.09, fc=COLOURS[k], ec="white", lw=1.2, zorder=3))
    if k in "+-":
        ax.text(x, y, k, ha="center", va="center", fontsize=9, color="white",
                fontweight="bold", zorder=4)

# annotations
ax.text(0, -0.02, "hydrophobic\ncore", ha="center", va="center", fontsize=9.5,
        color=DARK, zorder=2)
ax.annotate("charged and polar\ngroups face the water", (1.02, 0.12),
            (1.45, 0.6), fontsize=9.5, color=INK,
            arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.2))
# a hydrogen bond between two neighbouring surface polar dots
p1, p2 = pts[8], pts[10]
ax.plot([p1[0], p2[0]], [p1[1], p2[1]], ls=(0, (3, 3)), color=BLUE, lw=1.8, zorder=2)
ax.annotate("hydrogen bond", ((p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2),
            (1.5, -0.9), fontsize=9.5, color=BLUE,
            arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.1))
# ionic contact between the adjacent + and - dots
q1, q2 = pts[2], pts[3]
ax.plot([q1[0], q2[0]], [q1[1], q2[1]], ls=(0, (1, 2)), color=AMBER, lw=1.8, zorder=2)
ax.annotate("ionic contact", ((q1[0] + q2[0]) / 2, (q1[1] + q2[1]) / 2),
            (-2.1, 1.15), fontsize=9.5, color="#b45309",
            arrowprops=dict(arrowstyle="-|>", color=AMBER, lw=1.1))
ax.text(0, -1.45,
        "one chain, folded: water pushes grey (hydrophobic) side chains inward,\n"
        "and the surface contacts hold the shape",
        ha="center", fontsize=9.5, color=MUTED)
ax.set_xlim(-2.3, 2.5)
ax.set_ylim(-1.8, 1.5)
ax.set_aspect("equal")
ax.axis("off")
fig.tight_layout()
fig.savefig(FIGS / "folding-forces.svg", bbox_inches="tight")
plt.close(fig)
print("wrote folding-forces.svg")


# -------------------------------------------------------------- base pairing
def pair_panel(ax, wide_label, narrow_label, n_bonds, y):
    # backbone marks
    ax.vlines(0.0, y - 0.42, y + 0.42, color=DARK, lw=3)
    ax.vlines(5.0, y - 0.42, y + 0.42, color=DARK, lw=3)
    # purine (wide) and pyrimidine (narrow) blocks with facing edges
    ax.add_patch(FancyBboxPatch((0.12, y - 0.32), 2.5, 0.64,
                                boxstyle="round,pad=0.03", fc="#dbeafe", ec=BLUE, lw=1.5))
    ax.add_patch(FancyBboxPatch((3.28, y - 0.32), 1.6, 0.64,
                                boxstyle="round,pad=0.03", fc="#fef3c7", ec=AMBER, lw=1.5))
    ax.text(1.37, y, wide_label, ha="center", va="center", fontsize=15, color=INK)
    ax.text(4.08, y, narrow_label, ha="center", va="center", fontsize=15, color=INK)
    ys = np.linspace(y - 0.2, y + 0.2, n_bonds) if n_bonds > 1 else [y]
    for yy in ys:
        ax.plot([2.68, 3.24], [yy, yy], ls=(0, (2, 2)), color=RED, lw=1.8)
    ax.text(2.96, y + 0.42, f"{n_bonds} hydrogen bonds", ha="center",
            fontsize=9.5, color=RED)


fig, ax = plt.subplots(figsize=(7.0, 3.6))
pair_panel(ax, "adenine", "thymine", 2, 1.55)
pair_panel(ax, "guanine", "cytosine", 3, 0.0)
ax.text(0.0, 2.35, "backbone", ha="center", fontsize=9, color=DARK)
ax.text(5.0, 2.35, "backbone", ha="center", fontsize=9, color=DARK)
ax.text(2.5, -0.85, "a two-ring base always faces a one-ring base,\nso every pair spans the same width",
        ha="center", fontsize=9.5, color=MUTED)
ax.set_xlim(-0.7, 5.7)
ax.set_ylim(-1.3, 2.6)
ax.axis("off")
fig.tight_layout()
fig.savefig(FIGS / "base-pairing.svg", bbox_inches="tight")
plt.close(fig)
print("wrote base-pairing.svg")


# --------------------------------------------------------- bilayer + proteins
fig, ax = plt.subplots(figsize=(8.6, 3.6))

def lipid(ax, x, top=True):
    y_head = 2.1 if top else 0.1
    y_t1, y_t2 = (1.85, 1.35) if top else (0.35, 0.85)
    ax.add_patch(Circle((x, y_head), 0.115, fc=BLUE, ec="none"))
    for dx in (-0.05, 0.05):
        ax.plot([x + dx, x + dx], [y_t1, y_t2], color=GREY, lw=1.5)

xs = [x * 0.27 for x in range(32)]
skip_channel = (2.1, 3.15)   # x-range occupied by the channel
skip_receptor = (5.4, 6.6)   # x-range occupied by the receptor
for x in xs:
    if skip_channel[0] < x < skip_channel[1] or skip_receptor[0] < x < skip_receptor[1]:
        continue
    lipid(ax, x, top=True)
    lipid(ax, x, top=False)

# channel: two pillars with a pore between, ions passing through
for x0 in (2.15, 2.82):
    ax.add_patch(FancyBboxPatch((x0, 0.05), 0.28, 2.15, boxstyle="round,pad=0.02",
                                fc="#d1fae5", ec="#059669", lw=1.6))
for yy in (1.85, 1.1, 0.35):
    ax.add_patch(Circle((2.625, yy), 0.07, fc=AMBER, ec="none"))
ax.text(2.62, 2.62, "channel:\na lined pore", ha="center", fontsize=9.5, color="#047857")

# receptor: a blob with an outward-facing notch holding a small ligand
ax.add_patch(FancyBboxPatch((5.45, 0.05), 1.1, 2.15, boxstyle="round,pad=0.03",
                            fc="#ede9fe", ec="#7c3aed", lw=1.6))
ax.add_patch(Circle((6.0, 2.2), 0.24, fc="white", ec="#7c3aed", lw=1.4))
ax.add_patch(Circle((6.0, 2.26), 0.11, fc=RED, ec="none"))
ax.text(6.0, 2.72, "receptor: a binding\nsite facing outward", ha="center",
        fontsize=9.5, color="#6d28d9")
ax.text(8.45, 2.35, "water outside", fontsize=9, color=MUTED, ha="right")
ax.text(8.45, 1.1, "oily interior", fontsize=9, color=MUTED, ha="right")
ax.text(8.45, -0.15, "water inside", fontsize=9, color=MUTED, ha="right")
ax.set_xlim(-0.3, 8.6)
ax.set_ylim(-0.4, 3.15)
ax.set_aspect("equal")
ax.axis("off")
fig.tight_layout()
fig.savefig(FIGS / "bilayer-receptor.svg", bbox_inches="tight")
plt.close(fig)
print("wrote bilayer-receptor.svg")


# -------------------------------------------------------------- binding curve
fig, ax = plt.subplots(figsize=(6.6, 4.0))
c = np.logspace(-2, 2, 300)  # in multiples of Kd
frac = c / (c + 1)
ax.semilogx(c, frac, color=BLUE, lw=2.4)
ax.axvline(1, color=AMBER, ls="--", lw=1.4)
ax.axhline(0.5, color=GREY, ls=":", lw=1.1)
ax.annotate("at [ligand] = Kd,\nhalf the sites are occupied", (1, 0.5), (2.6, 0.28),
            fontsize=10, color="#b45309",
            arrowprops=dict(arrowstyle="-|>", color=AMBER, lw=1.3))
ax.set_xlabel("ligand concentration (multiples of Kd, log scale)")
ax.set_ylabel("fraction of sites occupied")
ax.set_ylim(0, 1.02)
sns.despine()
fig.tight_layout()
fig.savefig(FIGS / "binding-curve.svg", bbox_inches="tight")
plt.close(fig)
print("wrote binding-curve.svg")
