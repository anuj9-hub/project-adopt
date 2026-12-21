"""Compare prespecified early behaviours with subsequent day-7 gameplay."""

import pandas as pd
from scipy.stats import fisher_exact
from statsmodels.stats.multitest import multipletests
from statsmodels.stats.proportion import confint_proportions_2indep


def evidence(con):
    features = {
        "Ordered first win": "won is not null",
        "Fast ordered win (10 minutes)": "won <= opened + interval '10 minutes'",
        "Two or more first-day failures": "failures >= 2",
        "Tried quickplay": "quick_starts > 0",
    }
    rows = []
    for scope in ["All", "ANDROID", "IOS"]:
        for feature, expr in features.items():
            result = con.execute(
                f"""
                select coalesce({expr},false) as exposure,count(*) as n,countif(r.retained) as returned
                from fact_adoption a join fact_retention r on a.user_id=r.user_id and r.day_n=7
                where (?='All' or a.platform=?) group by 1
            """,
                [scope, scope],
            ).fetchall()
            groups = {g: (n, k) for g, n, k in result}
            if set(groups) != {False, True}:
                continue
            n1, k1 = groups[True]
            n0, k0 = groups[False]
            p = fisher_exact([[k1, n1 - k1], [k0, n0 - k0]]).pvalue
            lo, hi = confint_proportions_2indep(k1, n1, k0, n0, method="newcomb", compare="diff")
            rows.append(
                {
                    "scope": scope,
                    "exposure": feature,
                    "exposed": n1,
                    "exposed_returned": k1,
                    "reference": n0,
                    "reference_returned": k0,
                    "rate_exposed": k1 / n1,
                    "rate_reference": k0 / n0,
                    "difference": k1 / n1 - k0 / n0,
                    "relative_risk": (k1 / n1) / (k0 / n0) if k0 else None,
                    "low95": lo,
                    "high95": hi,
                    "p": p,
                }
            )
    df = pd.DataFrame(
        rows,
        columns=[
            "scope",
            "exposure",
            "exposed",
            "exposed_returned",
            "reference",
            "reference_returned",
            "rate_exposed",
            "rate_reference",
            "difference",
            "relative_risk",
            "low95",
            "high95",
            "p",
        ],
    )
    df["p_holm"] = df.groupby("scope")["p"].transform(lambda p: multipletests(p, method="holm")[1])
    return df


def scenario(
    volume, activation, lift, reach, takeup, retained_if_activated, retained_if_other, baseline_retention
):
    added = volume * reach * takeup * min(1 - activation, lift)
    retained = added * (retained_if_activated - retained_if_other)
    return added, retained, baseline_retention + retained / volume if volume else None
