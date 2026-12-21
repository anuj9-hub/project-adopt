from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

from adopt.statistics import scenario

BASE = Path(__file__).resolve().parents[1]
AGG = BASE / "data/aggregates"
st.set_page_config(page_title="ADOPT | Flood-It!", layout="wide")
st.title("Flood-It! product adoption")
st.caption(
    "Independent historical case study · June–October 2018 · Observed gameplay in an obfuscated public sample."
)


@st.cache_data
def load(name, timestamp):
    return pd.read_csv(AGG / (name + ".csv"))


def read(name):
    return load(name, (AGG / (name + ".csv")).stat().st_mtime_ns)


funnel = read("mart_funnel")
platform = st.sidebar.selectbox("Platform", ["All"] + sorted(funnel.platform.unique()))
weeks = ["All"] + sorted(funnel.cohort_week.unique())
week = st.sidebar.selectbox("First-open cohort week (UTC)", weeks)


def selected(df):
    if platform != "All" and "platform" in df:
        df = df[df.platform == platform]
    if week != "All" and "cohort_week" in df:
        df = df[df.cohort_week == week]
    return df


def rate(k, n):
    return f"{k / n:.1%}" if n else "Unavailable"


tabs = st.tabs(
    ["Overview", "Journeys", "Friction", "Retention", "Features & releases", "Evidence", "Interventions"]
)
with tabs[0]:
    hours = st.radio("Hours after first open", [1, 6, 24], index=2, horizontal=True)
    picked = selected(funnel.query("hours==@hours"))
    totals = picked[["opened", "started", "won", "repeated"]].sum()
    a, b, c = st.columns(3)
    a.metric("Eligible first-open users", f"{int(totals.opened):,}")
    b.metric("Ordered first win", rate(totals.won, totals.opened))
    c.metric("Another start after a win", rate(totals.repeated, totals.opened))
    st.plotly_chart(px.bar(x=totals.index, y=totals.values, labels={"x": "Ordered stage", "y": "Users"}))
    st.caption("A win must follow a start in the same game mode. Counts describe observed behaviour.")
    st.subheader("Acquisition source in the selected cohort")
    st.dataframe(picked.groupby("channel")[["opened", "won"]].sum())
    st.subheader("Weekly players with a completed game")
    st.caption(
        "All observed players by activity week. Cohort and platform filters above apply to first-open analyses."
    )
    st.line_chart(read("mart_weekly").set_index("week")["winners"])
with tabs[1]:
    st.write("Select a step to see the next distinct gameplay signal. Simultaneous events stay together.")
    step = st.selectbox("Step", [1, 2, 3, 4, 5])
    transitions = selected(read("mart_paths")).query("step==@step")
    st.dataframe(transitions.groupby(["action", "next_action"]).users.sum().nlargest(20).rename("Users"))
with tabs[2]:
    levels = (
        selected(read("mart_friction")).groupby("level")[["starters", "no_win", "repeated_failures"]].sum()
    )
    st.write(
        "Normal-mode levels ranked by players without an observed same-level win within the first 24 hours."
    )
    st.dataframe(levels.sort_values("no_win", ascending=False))
with tabs[3]:
    ret = selected(read("mart_retention")).groupby("day_n")[["eligible", "returned"]].sum()
    ret["return_rate"] = ret.returned / ret.eligible
    st.line_chart(ret["return_rate"])
    st.dataframe(ret)
    segs = selected(read("mart_segments")).groupby("segment")[["users", "eligible_d7", "retained_d7"]].sum()
    st.dataframe(segs)
with tabs[4]:
    st.dataframe(
        selected(read("mart_features")).drop(columns=["cohort_week", "platform"]).sum().rename("Users")
    )
    versions = (
        selected(read("mart_release"))
        .groupby("app_version")[["users", "won", "eligible_d7", "returned_d7", "exception_users"]]
        .sum()
    )
    st.dataframe(versions.sort_values("users", ascending=False))
    st.dataframe(selected(read("monitor")))
with tabs[5]:
    st.caption("Tests use all eligible weeks. The platform selector chooses a prespecified subgroup.")
    stats = read("statistics")
    st.dataframe(stats.query("scope==@platform"))
    st.write(
        "Effects are unadjusted risk differences with pointwise 95% intervals. Holm correction covers four comparisons per scope."
    )
with tabs[6]:
    st.dataframe(pd.read_csv(BASE / "docs/backlog.csv"))
    st.subheader("What if more players reached their first win?")
    st.caption(
        "Illustrative scenario. Edit the assumed effects. Baselines below use the full historical population."
    )
    current = read("rollup_funnel").query("hours==24").iloc[0]
    stat = read("statistics").query("scope=='All' and exposure=='Ordered first win'").iloc[0]
    volume = st.number_input("Future first-open users", 0, 10000000, 10000)
    a = st.slider("Baseline activation", 0.0, 1.0, float(current.won / current.opened))
    r = st.slider(
        "Baseline D7 return",
        0.0,
        1.0,
        float((stat.exposed_returned + stat.reference_returned) / (stat.exposed + stat.reference)),
    )
    lift = st.slider("Absolute activation lift in reached adopters", 0.0, 1.0, 0.05)
    reach = st.slider("Share reached", 0.0, 1.0, 0.50)
    take = st.slider("Share using the change among those reached", 0.0, 1.0, 0.80)
    success = st.slider("Assumed D7 return for newly activated users", 0.0, 1.0, float(stat.rate_exposed))
    other = st.slider(
        "Assumed counterfactual D7 return for those users", 0.0, 1.0, float(stat.rate_reference)
    )
    add, delta, end = scenario(volume, a, lift, reach, take, success, other, r)
    st.write(f"Additional activated users: {add:,.1f}. Change in retained users: {delta:+,.1f}.")
    st.write(
        f"Projected cohort D7: {end:.2%}"
        if end is not None and 0 <= end <= 1
        else "Projected rate unavailable for these inputs."
    )
