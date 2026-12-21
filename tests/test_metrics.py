import pandas as pd
import pytest

from adopt.inputs import ROOT
from adopt.statistics import scenario


def test_capped_scenario():
    assert scenario(100, 0.95, 0.3, 0.5, 1.0, 0.3, 0.1, 0.2) == pytest.approx((2.5, 0.5, 0.205))
    assert scenario(0, 0.5, 0.1, 1, 1, 0.3, 0.1, 0.2) == (0, 0, None)


def test_funnel_marts_reconcile():
    marts = pd.read_csv(ROOT / "data/aggregates/mart_funnel.csv")
    summary = pd.read_csv(ROOT / "data/aggregates/rollup_funnel.csv").set_index("hours")
    cols = ["opened", "started", "won", "repeated"]
    pd.testing.assert_frame_equal(marts.groupby("hours")[cols].sum(), summary[cols], check_dtype=False)
    assert (marts[cols].diff(axis=1).fillna(0) <= 0).all().all()


def test_retention_marts_reconcile():
    marts = pd.read_csv(ROOT / "data/aggregates/mart_retention.csv")
    s = pd.read_csv(ROOT / "data/aggregates/rollup_retention.csv").set_index("day_n")
    result = marts.groupby("day_n")[["eligible", "returned"]].sum()
    pd.testing.assert_frame_equal(result, s[["eligible", "returned"]], check_dtype=False)
    assert (marts.returned <= marts.rolling_returned).all() and (
        marts.rolling_returned <= marts.eligible
    ).all()


def test_app():
    from streamlit.testing.v1 import AppTest

    app = AppTest.from_file(str(ROOT / "app/streamlit_app.py"), default_timeout=40).run()
    assert not app.exception
    app.sidebar.selectbox[0].select("ANDROID").run()
    assert not app.exception
    assert int(app.metric[0].value.replace(",", "")) == 2828


def test_notebooks_are_valid():
    import nbformat

    paths = sorted((ROOT / "notebooks").glob("*.ipynb"))
    assert len(paths) == 6
    for p in paths:
        n = nbformat.read(p, 4)
        nbformat.validate(n)
        assert n.metadata.kernelspec.name == "adopt"
