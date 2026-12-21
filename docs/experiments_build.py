"""Recompute planning assumptions and per-arm sample sizes from the bundled aggregates."""

from math import ceil
from pathlib import Path

import pandas as pd
from statsmodels.stats.power import NormalIndPower
from statsmodels.stats.proportion import proportion_effectsize

root = Path(__file__).resolve().parents[1]
agg = root / "data/aggregates"
f = pd.read_csv(agg / "rollup_funnel.csv").query("hours==24").iloc[0]
l = pd.read_csv(agg / "rollup_levels.csv").query("level==1").iloc[0]
s = pd.read_csv(agg / "statistics.csv").query("scope=='All' and exposure=='Ordered first win'").iloc[0]
rows = []
for eid, metric, p, lift, vol, follow in [
    ("E1", "24h ordered first win per assigned first-open player", f.won / f.opened, 0.05, 150, 1),
    (
        "E2",
        "Same-level win in first day per assigned normal level-1 starter",
        1 - l.without_win / l.starters,
        0.06,
        70,
        1,
    ),
    ("E3", "D7 gameplay per assigned first-day winner", s.rate_exposed, 0.02, 80, 7),
]:
    alpha = 0.05 / 3
    arm = ceil(
        NormalIndPower().solve_power(
            abs(proportion_effectsize(p, p + lift)), alpha=alpha, power=0.8, ratio=1, alternative="two-sided"
        )
    )
    rows.append(
        {
            "id": eid,
            "primary_metric": metric,
            "historical_proxy": p,
            "mde_absolute": lift,
            "family_alpha": 0.05,
            "test_alpha": alpha,
            "power": 0.8,
            "per_arm": arm,
            "total": arm * 2,
            "assumed_eligible_per_day": vol,
            "minimum_days": max(14, ceil(2 * arm / vol)) + follow,
            "followup_days": follow,
        }
    )
pd.DataFrame(rows).to_csv(root / "docs/experiment_power.csv", index=False)
