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


def test_two_way_errors_match_a_standard_package():
    d = fake()
    ours = analyse.within_two_way(d, "y", ["x"])["x"]
    s = analyse.usable(d, "y", ["x"])
    fit = smf.ols("y ~ x + C(code)", s).fit(cov_type="cluster", cov_kwds={"groups": s[["code", "year"]].apply(lambda c: pd.factorize(c)[0]).to_numpy()})
    assert abs(ours["effect"] - fit.params["x"]) < 1e-6
    from scipy import stats
    se = (ours["high"] - ours["effect"]) / stats.t.ppf(0.975, 11)  # 12 years, the smaller grouping
    theirs = fit.bse["x"] / np.sqrt((fit.nobs - 1) / fit.df_resid)  # it also counts country effects as lost data, ours does not
    assert abs(se / theirs - 1) < 0.03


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


def test_removed_values_are_gone_and_records_are_kept():
    d = pd.read_csv(PANEL).set_index(["code", "year"])
    gone = pd.read_csv(PANEL.parent / "REMOVED.csv")
    assert all(pd.isna(d[r.column].get((r.code, r.year))) for r in gone.itertuples())
    assert pd.isna(d.life_expectancy["PSE", 2024]) and d.life_expectancy["PSE", 2023] < 66  # 2023 counts the war deaths
    assert pd.isna(d.unemployment["PSE", 1995]) and d.unemployment["PSE", 2005] > 15
    assert d.life_expectancy["GBR", 2023] > 80 and d.unemployment["USA", 2024] > 3


def test_conflict_and_food_prices_are_joined_to_the_right_country_and_year():
    import causes
    d = pd.read_csv(PANEL).set_index(["code", "year"])
    assert d.conflict_deaths["RWA", 1994] > 700_000 and d.conflict_deaths["ISL", 2010] == 0  # listed with no deaths is zero
    assert d.conflict_deaths["KHM", 1993] > 0  # named "Cambodia (Kampuchea)" in the source
    assert all(pd.isna(d.conflict_deaths[c, 2023]) for c in ("ISR", "PSE", "HKG")) and pd.isna(d.conflict_deaths["SDN", 2010])  # Gaza is counted under Israel; Hong Kong is not covered
    t = pd.DataFrame({"code": ["A", "A", "A", "B"], "year": [2000, 2001, 2003, 2002], "x": [1.0, 2.0, 5.0, 9.0]})
    assert causes.neighbour(t, "x", -1)[1] == 1 and np.isnan(causes.neighbour(t, "x", -1)[[0, 2, 3]]).all()  # a gap year is missing, not the last known value


def test_trust_is_matched_with_the_years_of_its_round():
    d = pd.DataFrame({"code": "A", "year": range(2015, 2023), "x": range(8), "trust": [np.nan] * 7 + [30.0]})
    d["round"] = sum(end * d.year.between(start, end) for end, start in analyse.ROUNDS.items())
    s = analyse.match_rounds(d, "trust", ["x"])
    assert len(s) == 1 and s.x.iloc[0] == 4.5  # 2017 to 2022, without 2015 and 2016


def test_random_effects_against_a_worked_example():
    """Three studies with equal errors: the mean is the plain mean, and tau follows from the spread."""
    import people
    t = pd.DataFrame({"effect": [1.0, 2.0, 3.0], "se": [0.5] * 3, "people": [1] * 3})
    r = people.combine(t)
    assert abs(r["effect"] - 2) < 1e-9
    assert abs((r["high"] - r["effect"]) - 4.302653 * 1 / np.sqrt(3)) < 1e-4  # spread of 1, two degrees of freedom


def test_regress_matches_a_standard_package():
    import people
    rng = np.random.default_rng(3)
    x, w, g = rng.normal(size=(300, 2)), rng.uniform(0.5, 2, 300), rng.integers(0, 40, 300)
    y = 1 + x @ [0.5, -1] + rng.normal(size=300)
    b, v = people.regress(y, pd.DataFrame(x), w, g)
    import statsmodels.api as sm
    fit = sm.WLS(y, sm.add_constant(x), weights=w).fit(cov_type="cluster", cov_kwds={"groups": g})
    assert np.allclose(b, fit.params) and np.allclose(np.sqrt(np.diag(v)), fit.bse)
