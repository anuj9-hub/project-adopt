from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

root = Path(__file__).resolve().parents[1]
d = root / "data/aggregates"
dest = root / "portfolio/assets"
plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 12,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.spines.left": False,
        "axes.edgecolor": "#C9D4D2",
        "text.color": "#193A37",
        "axes.labelcolor": "#34514E",
        "xtick.color": "#47625E",
        "ytick.color": "#34514E",
        "figure.facecolor": "white",
    }
)
f = pd.read_csv(d / "rollup_funnel.csv").query("hours==24").iloc[0]
fig, ax = plt.subplots(figsize=(8.6, 3.7), layout="constrained")
n = f[["opened", "started", "won", "repeated"]].astype(int)
bars = ax.barh(
    ["Eligible first opens", "Started a game", "Recorded an ordered win", "Started another game"],
    n,
    color=["#A9C2BD", "#6E9A90", "#1B766C", "#3D5957"],
    height=0.59,
)
ax.invert_yaxis()
ax.bar_label(bars, labels=[f"{v:,}" for v in n], padding=7, fontweight="bold")
ax.set_xlim(0, 4850)
ax.set_xlabel("Players within 24 hours")
ax.tick_params(length=0)
ax.xaxis.grid(True, alpha=0.12)
ax.set_axisbelow(True)
fig.savefig(dest / "funnel.png", dpi=155)
plt.close(fig)
s = pd.read_csv(d / "statistics.csv").query("exposure=='Ordered first win'")
fig, ax = plt.subplots(figsize=(8.6, 3.5), layout="constrained")
for i, row in enumerate(s.itertuples()):
    x = 100 * row.difference
    ax.errorbar(
        x,
        i,
        xerr=[[x - row.low95 * 100], [row.high95 * 100 - x]],
        fmt="o",
        capsize=5,
        color="#176D64",
        linewidth=2.5,
    )
    ax.text(row.high95 * 100 + 0.22, i, f"+{x:.2f} pp", va="center", fontsize=10)
ax.set_yticks(range(len(s)), ["All players", "Android", "iOS"])
ax.invert_yaxis()
ax.set_xlim(-0.2, 10.4)
ax.axvline(0, color="#58726D", lw=1)
ax.set_xlabel("Difference in D7 gameplay rate (percentage points), with 95% interval")
ax.tick_params(length=0)
ax.grid(axis="x", alpha=0.12)
fig.savefig(dest / "effect.png", dpi=155)
plt.close(fig)
r = pd.read_csv(d / "rollup_retention.csv")
fig, ax = plt.subplots(figsize=(8.6, 3.65), layout="constrained")
ax.plot(r.day_n, r.rate * 100, "o-", color="#147366", lw=2.7)
for p in r.itertuples():
    ax.annotate(
        f"{p.rate:.1%}", (p.day_n, p.rate * 100), xytext=(0, 8), textcoords="offset points", ha="center"
    )
ax.set_xticks(r.day_n)
ax.set_ylim(0, 24)
ax.set_xlabel("Days after the recorded first open")
ax.set_ylabel("Eligible players returning (%)")
ax.grid(axis="y", alpha=0.15)
fig.savefig(dest / "retention.png", dpi=155)
plt.close(fig)
