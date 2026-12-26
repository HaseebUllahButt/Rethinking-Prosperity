"""Checks on the method itself, using small invented tables with a known answer."""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

sys.path.insert(0, str(Path(__file__).parent))
import analyse  # noqa: E402

PANEL = Path(__file__).resolve().parent.parent / "data" / "panel.csv"


def fake(effect=2.0, seed=1):
    r = np.random.default_rng(seed)
    rows = []
    for c in range(40):
        level = r.normal(0, 5)
        for t in range(12):
            if r.random() < 0.25:
                continue
            x = level * 0.5 + 0.1 * t + r.normal()
            rows.append((f"C{c:02}", 2000 + t, x, effect * x - 3 * level + 0.4 * t + r.normal(0, 0.3)))
    return pd.DataFrame(rows, columns=["code", "year", "x", "y"])


def test_within_recovers_known_effect_despite_opposite_level_link():
    r = analyse.within(fake(), "y", ["x"])["x"]
    assert r["low"] < 2.0 < r["high"] and abs(r["effect"] - 2) < 0.1


def test_within_matches_standard_dummy_regression():
    d = fake()
    ours = analyse.within(d, "y", ["x"])["x"]["effect"]
    theirs = smf.ols("y ~ x + C(code) + C(year)", analyse.usable(d, "y", ["x"])).fit().params["x"]
    assert abs(ours - theirs) < 1e-6


def test_no_effect_is_not_found_too_often():
    hits = 0
    for seed in range(100):
        d = fake(0.0, seed)
        hits += analyse.within(d, "y", ["x"])["x"]["p"] < 0.05
    assert hits <= 13


def test_panel_has_no_totals_repeats_or_projections():
    d = pd.read_csv(PANEL)
    assert not d.duplicated(["code", "year"]).any()
    assert not {"WLD", "EUU", "OED", "HIC", "ARB", "SSF"} & set(d.code)
    assert d.code.nunique() <= 218 and d.year.max() <= 2024


def test_panel_matches_published_numbers():
    """Values read from the publishers' own pages, to catch unit or join mistakes."""
    d = pd.read_csv(PANEL).set_index(["code", "year"])
    assert d.suicide["KOR", 2019] == 25.1
    assert d.life_satisfaction["NAM", 2019] > 0 and d.wealth_top10["NAM", 2019] > 0  # country code "NA"
    assert 7.6 < d.life_satisfaction["FIN", 2019] < 8.0
    assert 60000 < d.gdp_pc_ppp["USA", 2019] < 75000
    assert 70 < d.household_debt["USA", 2019] < 80
    assert 0.65 < d.wealth_top10["USA", 2019] < 0.75
