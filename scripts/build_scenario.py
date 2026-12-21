"""Produce an editable, formula-driven scenario workbook from the analytical aggregates."""

from pathlib import Path

import pandas as pd
import xlsxwriter

root = Path(__file__).resolve().parents[1]
agg = root / "data/aggregates"
f = pd.read_csv(agg / "rollup_funnel.csv").query("hours==24").iloc[0]
r = pd.read_csv(agg / "statistics.csv").query("scope=='All' and exposure=='Ordered first win'").iloc[0]
out = root / "deliverables/Intervention_Scenarios.xlsx"
wb = xlsxwriter.Workbook(out)
s = wb.add_worksheet("Scenarios")
base = wb.add_worksheet("Historical")
title = wb.add_format({"bold": True, "font_size": 16, "font_color": "#173B3B"})
head = wb.add_format({"bold": True, "bg_color": "#D8E9E7", "text_wrap": True, "valign": "vcenter"})
note = wb.add_format({"font_color": "#48575A", "text_wrap": True, "valign": "vcenter"})


def fmt(pct=False, input=False):
    return wb.add_format(
        {
            "num_format": "0.00%" if pct else "#,##0.0;[Red](#,##0.0);0",
            "font_color": "#1457A6" if input else "#123C39",
            "bg_color": "#EDF5FF" if input else "#FFFFFF",
        }
    )


num, perc, entry, entrypct = fmt(), fmt(True), fmt(False, True), fmt(True, True)
for page in (s, base):
    page.hide_gridlines(2)
    page.set_column("A:A", 2)
    page.set_column("B:B", 43)
    page.freeze_panes(4, 2)
s.set_column("C:E", 18)
s.set_column("F:F", 69)
s.write("B2", "What if more players reached their first win?", title)
s.merge_range(
    "B3:F3",
    "Hypothetical scenarios for one future cohort. Blue cells are editable. Historical contrasts are observational.",
    note,
)
s.set_row(2, 34)
for col, h in enumerate(["Driver", "Conservative", "Base", "Optimistic", "How to interpret the input"], 1):
    s.write(4, col, h, head)
base.set_column("C:C", 20)
base.set_column("D:D", 66)
base.write("B2", "Observed historical baselines", title)
facts = [
    ("Eligible openers", f.opened, "rollup_funnel.csv, 24 hours"),
    ("Ordered first wins", f.won, "rollup_funnel.csv, 24 hours"),
    ("D7 eligible after win", r.exposed, "statistics.csv, All / Ordered first win"),
    ("D7 returns after win", r.exposed_returned, "statistics.csv, All / Ordered first win"),
    ("D7 eligible without win", r.reference, "statistics.csv, All / Ordered first win"),
    ("D7 returns without win", r.reference_returned, "statistics.csv, All / Ordered first win"),
]
for i, (label, val, source) in enumerate(facts, 5):
    base.write(i - 1, 1, label)
    base.write_number(i - 1, 2, int(val), num)
    base.write(i - 1, 3, source, note)
rates = [
    f.won / f.opened,
    (r.exposed_returned + r.reference_returned) / (r.exposed + r.reference),
    r.rate_exposed,
    r.rate_reference,
]
for i, (label, formula, value) in enumerate(
    zip(
        ["Activation", "D7 overall", "D7 after win", "D7 without win"],
        ["=C6/C5", "=(C8+C10)/(C7+C9)", "=C8/C7", "=C10/C9"],
        rates,
    ),
    12,
):
    base.write(i - 1, 1, label)
    base.write_formula(i - 1, 2, formula, perc, value)
labels = [
    ("Future first-open users", "Planning volume; hypothetical."),
    ("Historical activation", "Ordered first-day win divided by eligible openers."),
    ("Baseline activation override", "Optional. Blank uses historical activation."),
    ("Effective activation baseline", "Applied to the maximum feasible activation lift."),
    ("Target activation lift", "Absolute percentage-point gain among players reached and using the change."),
    ("Reach", "Fraction of the cohort offered the intervention."),
    ("Take-up among those reached", "Fraction exposed who actually use the change."),
    ("Baseline cohort D7", "Blank override below uses this historical D7 rate."),
    ("Baseline cohort D7 override", "Optional planning assumption."),
    ("Effective D7 baseline", "Used to calculate projected cohort retention."),
    ("D7 if newly activated", "Editable assumption; initialized from observed players with a win."),
    ("D7 counterfactual for the same users", "Editable assumption; initialized from players without a win."),
    ("Users using the change", "Volume × reach × take-up."),
    ("Additional first-day winners", "Capped absolute lift × users using the change."),
    ("Change in D7 retained users", "Additional winners × assumed D7 difference."),
    (
        "Projected D7 rate",
        "Expected rate under assumptions. Blank for zero volume or invalid projected rate.",
    ),
    ("Projected D7 players", "Future cohort size × projected D7 rate."),
    ("Change in cohort D7", "Projected minus effective D7 baseline."),
]
for row, (a, b) in enumerate(labels, 6):
    s.write(f"B{row}", a)
    s.write(f"F{row}", b, note)
    s.set_row(row - 1, 30)
for idx, col in enumerate("CDE"):
    volume = 10000
    lift = [0.02, 0.05, 0.08][idx]
    reach = [0.30, 0.5, 0.7][idx]
    take = [0.6, 0.8, 0.9][idx]
    used = volume * reach * take
    added = used * min(lift, 1 - rates[0])
    g = added * (rates[2] - rates[3])
    pred = rates[1] + g / volume

    def calc(row, e, value, format=perc, col=col):
        s.write_formula(f"{col}{row}", e.replace("@", col), format, value)

    for row, val, style in [
        (6, volume, entry),
        (10, lift, entrypct),
        (11, reach, entrypct),
        (12, take, entrypct),
        (16, rates[2], entrypct),
        (17, rates[3], entrypct),
    ]:
        s.write_number(f"{col}{row}", val, style)
    for row in (8, 14):
        s.write_blank(f"{col}{row}", None, entrypct)
    calc(7, "=Historical!$C$12", rates[0])
    calc(9, "=IF(ISNUMBER(@8),@8,@7)", rates[0])
    calc(13, "=Historical!$C$13", rates[1])
    calc(15, "=IF(ISNUMBER(@14),@14,@13)", rates[1])
    calc(18, "=@6*@11*@12", used, num)
    calc(19, "=@18*MIN(1-@9,@10)", added, num)
    calc(20, "=@19*(@16-@17)", g, num)
    calc(21, '=IF(@6=0,"",IF(OR(@15+@20/@6<0,@15+@20/@6>1),"",@15+@20/@6))', pred)
    calc(22, '=IF(ISNUMBER(@21),@6*@21,"")', volume * pred, num)
    calc(23, '=IF(ISNUMBER(@21),@21-@15,"")', pred - rates[1])
for row in (8, 10, 11, 12, 14, 16, 17):
    s.data_validation(
        f"C{row}:E{row}",
        {
            "validate": "decimal",
            "criteria": "between",
            "minimum": 0,
            "maximum": 1,
            "error_title": "Use a fraction",
            "error_message": "Enter a value from 0% to 100%.",
        },
    )
s.data_validation("C6:E6", {"validate": "integer", "criteria": "between", "minimum": 0, "maximum": 10000000})
s.set_landscape()
s.fit_to_pages(1, 1)
s.print_area("B2:F23")
wb.close()
