"""Generate the Part I act map for the part-opening overview page.

Run with: .venv/Scripts/python.exe scripts/figures/part1_map.py
Output committed to content/part1-foundations/figures/:
  part1-map.svg  nine chapters in four acts, each chapter framed as a question
"""

from pathlib import Path

import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle

OUT = Path(__file__).resolve().parents[2] / "content" / "part1-foundations" / "figures"
OUT.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="white", font="DejaVu Sans")

FAINT = "#94a3b8"
MUTED = "#475569"

ACTS = {
    "blue": dict(fill="#dbeafe", edge="#2563eb", text="#1e40af", sub="#1d4ed8"),
    "amber": dict(fill="#fef3c7", edge="#d97706", text="#92400e", sub="#b45309"),
    "teal": dict(fill="#ccfbf1", edge="#0d9488", text="#115e59", sub="#0f766e"),
    "rose": dict(fill="#fce7f3", edge="#db2777", text="#9d174d", sub="#be185d"),
    "grey": dict(fill="#e2e8f0", edge="#94a3b8", text="#334155", sub="#475569"),
}

fig, ax = plt.subplots(figsize=(8.6, 6.2))


def act_band(y0, label, colour):
    ax.add_patch(Rectangle((0.5, y0), 99, 18, fill=False, edgecolor=FAINT,
                           linewidth=0.9, linestyle=(0, (4, 3))))
    ax.text(2.2, y0 + 15.2, label, fontsize=10.5, color=ACTS[colour]["text"],
            fontweight="bold", va="center")


def chapter(x, w, y, question, chap, colour):
    c = ACTS[colour]
    ax.add_patch(FancyBboxPatch((x, y), w, 10,
                                boxstyle="round,pad=0,rounding_size=1.2",
                                facecolor=c["fill"], edgecolor=c["edge"],
                                linewidth=1.1))
    ax.text(x + w / 2, y + 6.4, question, fontsize=10, color=c["text"],
            fontweight="bold", ha="center", va="center")
    ax.text(x + w / 2, y + 3.0, chap, fontsize=8.2, color=c["sub"],
            ha="center", va="center")


def arrow(x0, y0, x1, y1):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>",
                                 mutation_scale=11, linewidth=1.3,
                                 color=MUTED))


# Act 1 — structure (top band: y 66..84, boxes at y 69)
act_band(66, "Structure", "blue")
chapter(2, 30, 69, "What are you made of?", "Ch 1 · Atoms and elements", "blue")
chapter(36, 28, 69, "How do atoms join?", "Ch 2 · Chemical bonding", "blue")
chapter(68, 30, 69, "Why do molecules stick?", "Ch 3 · Shape and forces", "blue")
arrow(32, 74, 36, 74)
arrow(64, 74, 68, 74)

# Act 2 — change (y 44..62)
act_band(44, "Change", "amber")
chapter(14, 32, 47, "How does matter change?", "Ch 4 · Chemical reactions", "amber")
chapter(52, 34, 47, "How do we count molecules?", "Ch 5 · Moles and concentration", "grey")
arrow(46, 52, 52, 52)

# Act 3 — what governs change (y 22..40)
act_band(22, "What governs change", "teal")
chapter(16, 32, 25, "Where does change rest?", "Ch 6 · Equilibrium", "teal")
chapter(54, 34, 25, "Which way, and how fast?", "Ch 8 · Energy and rates", "teal")
arrow(48, 30, 54, 30)

# Act 4 — two particles run the body (y 0..18)
act_band(0, "Two particles run the body", "rose")
chapter(12, 36, 3, "When protons change hands", "Ch 7 · Acids, bases, buffers", "rose")
chapter(54, 38, 3, "When electrons change hands", "Ch 9 · Oxidation and reduction", "rose")
arrow(48, 8, 54, 8)

# between-band arrows
arrow(50, 66, 50, 62.4)
arrow(50, 44, 50, 40.4)
arrow(50, 22, 50, 18.4)

ax.set_xlim(0, 100)
ax.set_ylim(-1, 85)
ax.axis("off")

fig.tight_layout()
fig.savefig(OUT / "part1-map.svg", bbox_inches="tight")
plt.close(fig)
print("wrote part1-map.svg")
