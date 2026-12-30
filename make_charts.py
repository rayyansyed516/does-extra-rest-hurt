"""Draws the two charts in the README. Usage: python make_charts.py"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from rest import groups, is_army_navy, summary

TEAL, GRAY, GOLD, INK, MUTED = "#08737a", "#b3aea6", "#f0b43c", "#1f2328", "#6b7280"
plt.rcParams.update({"font.size": 11, "text.color": INK})
G = groups()

# Win rate against what the ratings expected
fig, ax = plt.subplots(figsize=(9, 4.2))
for y, (name, r) in enumerate(reversed(G.items())):
    s = summary(r)
    n = s["games"]
    low, high = max(0, s["luck_low"] / n), min(1, s["luck_high"] / n)
    ax.plot([low, high], [y, y], color="#e3dfd6", lw=16, solid_capstyle="round", zorder=1)
    ax.scatter(s["expected"] / n, y, s=110, color=GRAY, zorder=2, label="Expected from ratings" if y == 0 else None)
    ax.scatter(s["won"] / n, y, s=110, color=TEAL, zorder=3, label="Actual" if y == 0 else None)
    ax.text(1.02, y, f"{s['won']} of {n} won, {s['expected']} expected", va="center", fontsize=10.5)
ax.set_yticks(range(3), list(reversed(G)))
ax.set_ylim(-0.6, 2.9)
ax.set_xlim(0, 1)
ax.set_xticks([0, .25, .5, .75, 1], ["0%", "25%", "50%", "75%", "100%"])
ax.set_xlabel("Games won by the rested team (light band = normal luck)", color=MUTED)
ax.tick_params(length=0)
ax.spines[:].set_visible(False)
ax.legend(frameon=False, ncol=2, loc="upper left", bbox_to_anchor=(0, 1.06))
fig.suptitle("A few extra days didn't hurt. A longer break looks bad, at first.", x=0.02, ha="left",
             fontsize=14, weight="bold")
fig.tight_layout()
fig.savefig("images/rest_gap.png", dpi=160)

# The 20 games with the biggest gaps, by opponent
big = G["10 or more extra days"].copy()
big["service"] = is_army_navy(big)
big = big.sort_values(["service", "season"], ascending=[False, True]).reset_index(drop=True)
fig, ax = plt.subplots(figsize=(9, 5.2))
for i, g in big.iterrows():
    row, col = divmod(i, 4)
    ax.add_patch(plt.Rectangle((col, -row), 0.94, 0.86, color=GOLD if g["service"] else "#ece8df"))
    ax.text(col + 0.06, -row + 0.60, str(g["season"]), fontsize=9.5, color="#4b5563")
    ax.text(col + 0.06, -row + 0.20, g["other"], fontsize=12, weight="bold")
    ax.text(col + 0.88, -row + 0.60, "lost" if g["won"] else "won", fontsize=9.5, ha="right",
            weight="normal" if g["won"] else "bold")
ax.set_xlim(0, 4)
ax.set_ylim(-4.05, 1)
ax.axis("off")
fig.suptitle("Who they were playing: Army or Navy in 14 of 20 games", x=0.02, ha="left", fontsize=14, weight="bold")
fig.text(0.02, 0.895, "Each box is the team with less rest, in games with a gap of 10 or more days", color=MUTED)
fig.subplots_adjust(left=0.02, right=0.98, top=0.87, bottom=0.02)
fig.savefig("images/army_navy.png", dpi=160)
