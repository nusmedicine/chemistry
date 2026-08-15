"""Generate the chapter 12 three-point contact figure.

Run with: .venv/Scripts/python.exe scripts/figures/ch12_threepoint.py
Output committed to content/part2-organic/figures/:
  three-point.svg   Easson-Stedman/Ogston three-point attachment: one
                    enantiomer of alanine lands all three groups on their
                    matching surface sites; the mirror form manages two at
                    best, however it is turned.

Kept separate from ch12_stereo.py so the aligned SDF pair (whose atom
indices the chem-superpose widget hardcodes) is never regenerated as a
side effect.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.patches import Circle, FancyBboxPatch

FIGS = Path(__file__).resolve().parents[2] / "content" / "part2-organic" / "figures"
FIGS.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="white", font="DejaVu Sans")

INK = "#0f172a"
MUTED = "#475569"
FAINT = "#94a3b8"
SURFACE = "#e2e8f0"
BLUE = "#2563eb"    # carboxylate group + its site
AMBER = "#d97706"   # ammonium group + its site
TEAL = "#0d9488"    # methyl group + its site
GREY = "#94a3b8"    # the H, pointing away
BAD = "#b91c1c"

# Site x-positions on the enzyme surface, shared by both panels.
SITES = [(1.1, BLUE, "binds COO⁻"), (2.5, AMBER, "binds NH₃⁺"), (3.9, TEAL, "holds CH₃")]
SITE_Y = 1.0
GROUP_Y = 1.95
CENTRE = (2.5, 2.75)

fig, axes = plt.subplots(1, 2, figsize=(8.6, 3.6))

for ax, mirrored in zip(axes, (False, True)):
    # Enzyme surface with three coloured sites.
    ax.add_patch(
        FancyBboxPatch((0.25, 0.1), 4.5, 0.9, boxstyle="round,pad=0.02,rounding_size=0.12",
                       facecolor=SURFACE, edgecolor=FAINT, linewidth=1)
    )
    ax.text(2.5, 0.38, "enzyme surface", ha="center", va="center", fontsize=9.5, color=MUTED)
    for x, colour, label in SITES:
        ax.add_patch(Circle((x, SITE_Y), 0.17, facecolor="white", edgecolor=colour, linewidth=2.2))
        ax.text(x, 0.72, label, ha="center", va="center", fontsize=7.8, color=colour)

    # The molecule: central carbon with three positions facing the surface
    # and one pointing away. The L form lands all three groups on their
    # sites. The mirror form, turned to its best orientation, matches two —
    # the third site gets the H, and the CH3 is forced to point away.
    if mirrored:
        downs = [(1.1, BLUE, "COO⁻"), (2.5, AMBER, "NH₃⁺"), (3.9, GREY, "H")]
        up = (TEAL, "CH₃")
    else:
        downs = [(1.1, BLUE, "COO⁻"), (2.5, AMBER, "NH₃⁺"), (3.9, TEAL, "CH₃")]
        up = (GREY, "H")

    ax.add_patch(Circle(CENTRE, 0.13, facecolor=INK, edgecolor=INK))
    ax.plot([CENTRE[0], CENTRE[0]], [CENTRE[1] + 0.13, 3.35], color=FAINT, linewidth=1.6)
    ax.add_patch(Circle((CENTRE[0], 3.5), 0.14,
                        facecolor="white" if up[1] == "H" else up[0],
                        edgecolor=up[0], linewidth=1.8))
    ax.text(CENTRE[0] + 0.32, 3.5, up[1], ha="left", va="center", fontsize=9,
            color=MUTED if up[1] == "H" else up[0])

    site_by_x = {x: colour for x, colour, _ in SITES}
    for x, colour, label in downs:
        ax.plot([CENTRE[0], x], [CENTRE[1] - 0.1, GROUP_Y + 0.16], color=FAINT, linewidth=1.6)
        ax.add_patch(Circle((x, GROUP_Y), 0.2,
                            facecolor="white" if label == "H" else colour,
                            edgecolor=colour, linewidth=1.8))
        ax.text(x, GROUP_Y + 0.42, label, ha="center", va="center", fontsize=8.6,
                color=MUTED if label == "H" else colour)
        if site_by_x[x] == colour:
            ax.plot([x, x], [GROUP_Y - 0.22, SITE_Y + 0.2], color=colour,
                    linewidth=1.6, linestyle=(0, (3, 2)))
        else:
            ax.plot([x, x], [GROUP_Y - 0.22, SITE_Y + 0.26], color=BAD,
                    linewidth=1.4, linestyle=(0, (1, 2)))
            ax.text(x, (GROUP_Y + SITE_Y) / 2 - 0.02, "×", ha="center", va="center",
                    fontsize=13, color=BAD, fontweight="bold")

    title = ("L-alanine: all three contacts made" if not mirrored
             else "D-alanine: two contacts at best, however it turns")
    ax.set_title(title, fontsize=10.5, color=INK, pad=8)

    ax.set_xlim(0, 5)
    ax.set_ylim(0, 3.95)
    ax.set_aspect("equal")
    ax.axis("off")

fig.tight_layout()
fig.savefig(FIGS / "three-point.svg", bbox_inches="tight")
plt.close(fig)
print("wrote three-point.svg")
