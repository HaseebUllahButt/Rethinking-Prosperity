"""Run every test in paper/ANALYSIS_PLAN.md and save the results.

    python pipeline/analyse.py

Income effects are per doubling of income. Suicide effects are percent changes;
the other outcomes are in their own units.
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from statsmodels.stats.multitest import multipletests

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "results"
DOUBLING = np.log(2)

MAIN = ["log_suicide", "life_satisfaction", "social_support", "trust"]
SECOND = ["negative_affect", "one_person_households", "marriage_rate", "divorce_rate", "fertility"]
# Trust is published by survey round, under the last year of the round. The survey itself can be up to five years older.
ROUNDS = {1984: 1981, 1993: 1989, 1998: 1994, 2004: 1999, 2010: 2005, 2014: 2011, 2022: 2017}
STRAIN = ["household_debt", "log_house_price", "gini", "wealth_top10", "unemployment"]


def load():
    d = pd.read_csv(ROOT / "data" / "panel.csv")
    d["log_gdp"] = np.log(d.gdp_pc_ppp)
    d["log_gdp_maddison"] = np.log(d.gdp_pc_maddison)
    d["log_gdp_usd"] = np.log(d.gdp_pc_usd)
    d["log_suicide"] = 100 * np.log(d.suicide.where(d.suicide > 0))
    d["log_suicide_registered"] = 100 * np.log(d.suicide_registered.where(d.suicide_registered > 0))
    d["log_house_price"] = np.log(d.house_price_to_income)
    d["round"] = sum(end * d.year.between(start, end) for end, start in ROUNDS.items())
    for c in ("social_support", "negative_affect", "positive_affect"):
        d[c] = 100 * d[c]  # percent of people
    return d


def match_rounds(d, y, xs):
    """Give each trust survey the average of the other measures over the years of its round."""
    if y != "trust":
        return d
    s = d[d.trust.notna()].copy()
    means = d.groupby(["code", "round"])[list(xs)].mean()
    s[list(xs)] = means.reindex(pd.MultiIndex.from_arrays([s.code, s["round"]])).to_numpy()
    return s


def usable(d, y, xs):
    """Rows with every value present, from countries seen at least twice."""
    d = match_rounds(d, y, xs)
    s = d.dropna(subset=[y, *xs])
    return s[s.groupby("code").year.transform("size") >= 2]


def demean(s, columns, year_effects=True):
    """Remove country (and year) averages. Repeats because the table has gaps."""
    m = s[columns].to_numpy(float).copy()
    groups = [pd.factorize(s.code)[0]] + ([pd.factorize(s.year)[0]] if year_effects else [])
    for _ in range(2000):
        before = m.copy()
        for g in groups:
            size = np.bincount(g)
            for j in range(m.shape[1]):
                m[:, j] -= (np.bincount(g, m[:, j]) / size)[g]
        if np.abs(m - before).max() < 1e-9:
            break
    return m


def within(d, y, xs, year_effects=True):
    """Country and year fixed effects. Errors grouped by country."""
    s = usable(d, y, xs)
    m = demean(s, [y, *xs], year_effects)
    fit = sm.OLS(m[:, 0], m[:, 1:]).fit()
    codes = pd.factorize(s.code)[0]
    n, g, k = len(s), s.code.nunique(), len(xs)
    absorbed = s.year.nunique() - 1 if year_effects else 0
    scores = pd.DataFrame(m[:, 1:] * fit.resid[:, None]).groupby(codes).sum().to_numpy()
    bread = np.linalg.inv(m[:, 1:].T @ m[:, 1:])
    # country effects are nested in the error groups, so they do not use up degrees of freedom
    adjust = g / (g - 1) * (n - 1) / (n - k - absorbed)
    se = np.sqrt(np.diag(adjust * bread @ scores.T @ scores @ bread))
    return pack(fit.params, se, xs, n, g, g - 1)


def pack(params, se, names, n, g, dof):
    from scipy import stats
    crit = stats.t.ppf(0.975, dof)
    out = {}
    for b, e, x in zip(params, se, names):
        scale = DOUBLING if x.startswith("log_gdp") else 1
        out[x] = {"effect": b * scale, "low": (b - crit * e) * scale, "high": (b + crit * e) * scale,
                  "p": float(2 * stats.t.sf(abs(b / e), dof)), "rows": int(n), "countries": int(g)}
    return out


def between(d, y, x="log_gdp"):
    s = usable(d, y, [x]).groupby("code")[[y, x]].mean()
    fit = sm.OLS(s[y], sm.add_constant(s[[x]])).fit(cov_type="HC3")
    r = pack([fit.params[x]], [fit.bse[x]], [x], len(s), len(s), len(s) - 2)[x]
    r["r"] = float(s[y].corr(s[x]))
    return r


def changes(d, y, x="log_gdp", k=3, gap=8):
    """First three against last three observations of each country."""
    rows = []
    d = match_rounds(d, y, [x])
    for code, s in d.dropna(subset=[y, x]).sort_values("year").groupby("code"):
        kk = min(k, len(s) // 2)
        if kk == 0:
            continue
        a, b = s.head(kk), s.tail(kk)
        span = b.year.mean() - a.year.mean()
        if span >= gap:
            rows.append({"code": code, "country": s.country.iloc[0], "region": s.region.iloc[0],
                         "income_group": s.income_group.iloc[0], "from": a.year.mean(), "to": b.year.mean(), "span": span,
                         "start_income": a[x].mean(), "dx": b[x].mean() - a[x].mean(),
                         "start": a[y].mean(), "dy": b[y].mean() - a[y].mean()})
    return pd.DataFrame(rows)


def long_change(d, y, x="log_gdp", full=False):
    c = changes(d, y, x)
    if full:  # only countries with six or more observations, so both ends have three
        n = d.dropna(subset=[y, x]).groupby("code").size()
        c = c[c.code.map(n) >= 6]
    if len(c) < 20:
        return None
    # change per ten years, so countries with different spans can be compared
    c["gx"], c["gy"] = c.dx / c.span * 10, c.dy / c.span * 10
    fit = sm.OLS(c.gy, sm.add_constant(c[["gx"]])).fit(cov_type="HC3")
    r = pack([fit.params.gx], [fit.bse.gx], ["log_gdp"], len(c), len(c), len(c) - 2)["log_gdp"]
    r["average_change_per_decade"] = float(fit.params.const + fit.params.gx * c.gx.mean())
    t = sm.OLS(c.gy, np.ones(len(c))).fit(cov_type="HC3")
    r["average_low"], r["average_high"] = map(float, t.conf_int().iloc[0])
    return r


def adjust(rows):
    """Benjamini and Hochberg correction across a family of tests."""
    ps = [r["p"] for r in rows]
    for r, q in zip(rows, multipletests(ps, method="fdr_bh")[1]):
        r["q"] = float(q)
    return rows


def main_table(d):
    out = []
    for y in MAIN + SECOND:
        for name, r in (("between", between(d, y)), ("within", within(d, y, ["log_gdp"])["log_gdp"]), ("long_change", long_change(d, y))):
            if r:
                out.append({"outcome": y, "family": "main" if y in MAIN else "secondary", "test": name, **r})
    for t in ("between", "within", "long_change"):
        for f in ("main", "secondary"):
            adjust([r for r in out if r["test"] == t and r["family"] == f])
    return out


def checks(d):
    out = []
    pre = d[d.year < 2020]
    clean = d[d.suicide_registered.notna()]
    versions = {
        "main": (d, {}), "before 2020": (pre, {}), "maddison": (d, {"x": "log_gdp_maddison"}),
        "us dollars": (d, {"x": "log_gdp_usd"}), "no year effects": (d, {"year_effects": False}),
        "over 1 million people": (d[d.groupby("code").population.transform("mean") > 1e6], {}),
    }
    for y in MAIN + ["negative_affect"]:
        for name, (s, o) in versions.items():
            x = o.get("x", "log_gdp")
            out.append({"outcome": y, "check": name, **within(s, y, [x], o.get("year_effects", True))[x]})
        # each region has its own world events, so countries are compared only with their neighbours
        blocks = d.assign(year=pd.factorize(d.region + d.year.astype(str))[0])
        out.append({"outcome": y, "check": "region by year effects", **within(blocks, y, ["log_gdp"])["log_gdp"]})
        s = usable(d, y, ["log_gdp"])
        drops = {c: within(s[s.code != c], y, ["log_gdp"])["log_gdp"]["effect"] for c in s.code.unique()}
        lo, hi = min(drops, key=drops.get), max(drops, key=drops.get)
        out.append({"outcome": y, "check": "leave one country out", "effect": float(np.median(list(drops.values()))),
                    "low": drops[lo], "high": drops[hi], "p": None, "countries": len(drops), "rows": len(s), "note": f"lowest without {lo}, highest without {hi}"})
    out.append({"outcome": "log_suicide", "check": "registered deaths, 2000 on", **within(clean[clean.year >= 2000], "log_suicide_registered", ["log_gdp"])["log_gdp"]})
    out.append({"outcome": "log_suicide", "check": "registered deaths, 1990 on", **within(clean, "log_suicide_registered", ["log_gdp"])["log_gdp"]})
    out.append({"outcome": "log_suicide", "check": "WHO estimates, same countries as registered", **within(clean, "log_suicide", ["log_gdp"])["log_gdp"]})
    recorded = set(clean[clean.year >= 2000].code)
    for name, part in (("countries with death records", d[d.code.isin(recorded)]), ("countries without death records", d[~d.code.isin(recorded)])):
        out.append({"outcome": "log_suicide", "check": name, **within(part, "log_suicide", ["log_gdp"])["log_gdp"]})
    out.append({"outcome": "log_suicide", "check": "plain rate per 100,000", **within(d, "suicide", ["log_gdp"])["log_gdp"]})
    return out


def strain(d):
    """Does each kind of strain go with worse outcomes once income is held fixed?"""
    out = []
    for y in MAIN + ["negative_affect"]:
        for z in STRAIN:
            s = d.copy()
            t = usable(s, y, ["log_gdp", z])
            if t.code.nunique() < 20:
                continue
            sd = t[z].sub(t.groupby("code")[z].transform("mean")).std()
            s["z"] = s[z] / sd  # one typical within-country move
            r = within(s, y, ["log_gdp", "z"])["z"]
            out.append({"outcome": y, "strain": z, "one_move": float(sd), **r})
    return adjust(out)


def strain_surveyed(d):
    """Unemployment again, with only the years that have a national survey."""
    out = []
    for y in MAIN + ["negative_affect"]:
        t = usable(d, y, ["log_gdp", "unemployment_surveyed"])
        sd = t.unemployment_surveyed.sub(t.groupby("code").unemployment_surveyed.transform("mean")).std()
        out.append({"outcome": y, "one_move": float(sd), **within(d.assign(z=d.unemployment_surveyed / sd), y, ["log_gdp", "z"])["z"]})
    return out


def strain_joint(d):
    out = []
    for y in MAIN + ["negative_affect"]:
        xs = ["log_gdp", "household_debt", "log_house_price", "unemployment", "wealth_top10"]
        s = usable(d, y, xs)
        if s.code.nunique() < 20:
            continue
        for x, r in within(d, y, xs).items():
            out.append({"outcome": y, "term": x, **r})
    return out


def by_income(d):
    """Separate income links for rich and poorer countries, by average income over the period."""
    out = []
    for y in MAIN + ["negative_affect"]:
        s = usable(d, y, ["log_gdp"]).copy()
        mean = s.groupby("code").log_gdp.transform("mean")
        s["log_gdp_gap"] = s.log_gdp * (mean - mean.mean())
        r = within(s, y, ["log_gdp", "log_gdp_gap"])["log_gdp_gap"]
        out.append({"outcome": y, "group": "difference per doubling of average income", **{k: (v * DOUBLING if k in ("effect", "low", "high") else v) for k, v in r.items()}})
        for name, part in (("high income", s[s.income_group == "High income"]), ("other", s[s.income_group != "High income"])):
            out.append({"outcome": y, "group": name, **within(part, y, ["log_gdp"])["log_gdp"]})
    return out


def paradox(d):
    """How common is growth with a worse outcome? One row per country."""
    base, rows = None, []
    worse = {"suicide": 1, "life_satisfaction": -1, "social_support": -1, "trust": -1, "negative_affect": 1}
    for y, bad in worse.items():
        c = changes(d, y)
        c["income_change_pct"] = 100 * (np.exp(c.dx) - 1)
        c["worse"] = c.dy * bad > 0
        c["outcome"] = y
        rows.append(c)
        grew = c[c.dx > 0]
        base = (base or []) + [{"outcome": y, "countries": len(c), "grew": len(grew), "grew_and_worse": int(grew.worse.sum()),
                                "share_worse": float(grew.worse.mean()),
                                "shrank": int((c.dx <= 0).sum()), "shrank_and_worse": int(c[c.dx <= 0].worse.sum())}]
    pd.concat(rows).to_csv(RESULTS / "country_changes.csv", index=False)
    return base


def long_full(d):
    """The long change with only the countries that have three separate observations at each end."""
    out = []
    for y, bad in (("log_suicide", 1), ("life_satisfaction", -1), ("social_support", -1), ("negative_affect", 1)):
        n = d.dropna(subset=[y, "log_gdp"]).groupby("code").size()
        c = changes(d, y)
        c = c[c.code.map(n) >= 6]
        grew = c[c.dx > 0]
        out.append({"outcome": y, **long_change(d, y, full=True), "grew": len(grew), "grew_and_worse": int((grew.dy * bad > 0).sum())})
    return out


def groups(d):
    """Groups from the starting years only, compared on what changed afterwards."""
    start = d[d.year.between(2000, 2010)].groupby("code")[["public_health_spend", "corruption_control", "social_support"]].mean().dropna()
    z = (start - start.mean()) / start.std()
    start["public"] = z[["public_health_spend", "corruption_control"]].mean(axis=1) >= z[["public_health_spend", "corruption_control"]].mean(axis=1).median()
    start["ties"] = start.social_support >= start.social_support.median()
    label = {(True, True): "Strong services, strong ties", (True, False): "Strong services, weak ties",
             (False, True): "Weak services, strong ties", (False, False): "Weak services, weak ties"}
    start["group"] = [label[(p, t)] for p, t in zip(start.public, start.ties)]
    start.to_csv(RESULTS / "group_members.csv")
    out = []
    for y in ["log_suicide", "life_satisfaction", "negative_affect", "trust"]:
        c = changes(d, y).merge(start.group.rename("group"), left_on="code", right_index=True)
        c["rate"] = c.dy / c.span * 10
        for g, s in c.groupby("group"):
            m, e = s.rate.mean(), s.rate.std(ddof=1) / np.sqrt(len(s))
            out.append({"outcome": y, "group": g, "countries": len(s), "change_per_decade": m, "low": m - 1.96 * e, "high": m + 1.96 * e,
                        "start_level": s.start.mean()})
    return out


def world_trends(d):
    """Averages over a fixed set of countries, so entry of new countries cannot move the line."""
    out = []
    for y, first, last, share in (("suicide", 2000, 2023, 1.0), ("life_satisfaction", 2006, 2023, 0.75), ("social_support", 2006, 2023, 0.75),
                                  ("negative_affect", 2006, 2023, 0.75), ("gdp_pc_ppp", 2000, 2023, 1.0)):
        s = d[d.year.between(first, last)].dropna(subset=[y])
        n = s.groupby("code").year.nunique()
        s = s[s.code.isin(n[n >= share * (last - first + 1)].index)]
        wide = s.pivot(index="year", columns="code", values=y).interpolate(limit_area="inside") if share < 1 else s.pivot(index="year", columns="code", values=y)
        wide = wide.dropna(axis=1)
        pop = d[d.year == 2015].set_index("code").population.reindex(wide.columns)
        ok = pop.notna()
        for year, row in wide.iterrows():
            out.append({"outcome": y, "year": int(year), "countries": wide.shape[1], "mean": float(row.mean()),
                        "population_weighted": float(np.average(row[ok], weights=pop[ok]))})
    return out


def shared_trend(d):
    """Exploratory. What happens over time at the same income? Change per ten years."""
    out = []
    d = d.assign(decade=(d.year - 2010) / 10)
    first = d.dropna(subset=["negative_affect"]).groupby("code").year.min()
    last = d.dropna(subset=["negative_affect"]).groupby("code").year.max()
    steady = first.index[(first <= 2008) & (last >= 2021)]
    samples = {"all": d, "before 2020": d[d.year < 2020], "high income": d[d.income_group == "High income"],
               "other": d[d.income_group != "High income"], "same countries throughout": d[d.code.isin(steady)],
               "no conflict region (without Middle East)": d[~d.region.str.contains("Middle East")]}
    for y in ["log_suicide", "life_satisfaction", "social_support", "negative_affect", "positive_affect", "trust"]:
        for name, s in samples.items():
            r, raw = within_two_way(s, y, ["log_gdp", "decade"]), within_two_way(s, y, ["decade"])["decade"]
            out.append({"outcome": y, "sample": name, **r["decade"], "income_effect": r["log_gdp"]["effect"],
                        "raw_trend": raw["effect"], "raw_low": raw["low"], "raw_high": raw["high"]})
    return out


def within_two_way(d, y, xs, weight=None):
    """Country effects only. Errors grouped by country and also by year, because a world event moves many countries at once."""
    s = usable(d, y, xs if weight is None else [*xs, weight])
    w = np.ones(len(s)) if weight is None else s[weight].to_numpy(float)
    codes, years = pd.factorize(s.code)[0], pd.factorize(s.year)[0]
    m = s[[y, *xs]].to_numpy(float)
    means = np.stack([np.bincount(codes, w * v) / np.bincount(codes, w) for v in m.T], axis=1)
    m = (m - means[codes]) * np.sqrt(w)[:, None]
    x = m[:, 1:]
    bread = np.linalg.inv(x.T @ x)
    b = bread @ x.T @ m[:, 0]
    scores = x * (m[:, 0] - x @ b)[:, None]

    def meat(g):
        t = np.stack([np.bincount(g, v) for v in scores.T], axis=1)
        return len(t) / (len(t) - 1) * t.T @ t

    cover = bread @ (meat(codes) + meat(years) - meat(np.arange(len(s)))) @ bread
    groups = min(s.code.nunique(), s.year.nunique())  # the smaller number of groups limits what we can know
    return pack(b, np.sqrt(np.clip(np.diag(cover), 0, None)), xs, len(s), s.code.nunique(), groups - 1)


def trend_checks(d):
    """Exploratory. Harder tests of the change over time at the same income, and where it is largest."""
    d = d.assign(decade=(d.year - 2010) / 10)
    size = d[d.year == 2015].set_index("code").population
    d["people"] = d.code.map(size)
    regions = sorted(d.region.unique())
    samples = {"all": d, "before 2020": d[d.year < 2020],
               **{f"without {r}": d[d.region != r] for r in regions}, **{f"only {r}": d[d.region == r] for r in regions if r != "North America"},
               **{g: d[d.income_group == g] for g in ("Low income", "Lower middle income", "Upper middle income", "High income")}}
    # quarters by income in the first survey year, so later growth cannot move a country between groups
    first = d.dropna(subset=["negative_affect", "log_gdp"]).sort_values("year").groupby("code").log_gdp.first()
    quarter = d.code.map(pd.qcut(first, 4, labels=["poorest", "second", "third", "richest"]).astype(str))
    samples |= {f"{q} quarter at the start": d[quarter == q] for q in ("poorest", "second", "third", "richest")}
    out = []
    for y in ("negative_affect", "social_support"):
        for name, s in samples.items():
            out.append({"outcome": y, "sample": name, **within_two_way(s, y, ["log_gdp", "decade"])["decade"]})
        out.append({"outcome": y, "sample": "weighted by population", **within_two_way(d, y, ["log_gdp", "decade"], "people")["decade"]})
        known = d.dropna(subset=["unemployment"])  # the same rows with and without unemployment, so only the control differs
        out.append({"outcome": y, "sample": "rows with unemployment", **within_two_way(known, y, ["log_gdp", "decade"])["decade"]})
        out.append({"outcome": y, "sample": "unemployment held fixed", **within_two_way(known, y, ["log_gdp", "unemployment", "decade"])["decade"]})
    return out


def own_trends(d):
    """Exploratory. A harder test: each country may also have its own straight-line trend."""
    out = []
    for y in ["log_suicide", "life_satisfaction", "social_support", "negative_affect"]:
        s = usable(d, y, ["log_gdp"])
        s = s[s.groupby("code").year.transform("size") >= 5].copy()
        for c in (y, "log_gdp"):
            s[c] = s.groupby("code", group_keys=False).apply(
                lambda g: g[c] - np.polyval(np.polyfit(g.year - 2010, g[c], 1), g.year - 2010))
        out.append({"outcome": y, **within(s, y, ["log_gdp"])["log_gdp"]})
    return out


def good_and_bad_years(d):
    """Exploratory. Yearly change in the outcome against income gains and income losses of ten percent."""
    out = []
    s = d.sort_values(["code", "year"]).copy()
    next_year = s.groupby("code").year.diff() == 1
    dx = s.groupby("code").log_gdp.diff().where(next_year)
    s["gain"], s["loss"] = dx.clip(lower=0) / np.log(1.1), (-dx).clip(lower=0) / -np.log(0.9)
    for y in ["log_suicide", "life_satisfaction", "social_support", "negative_affect"]:
        s["dy"] = s.groupby("code")[y].diff().where(next_year)
        q = s.dropna(subset=["dy", "gain", "loss"])
        x = pd.concat([q[["gain", "loss"]], pd.get_dummies(q.year, dtype=float)], axis=1)
        fit = sm.OLS(q.dy, x).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(q.code)[0]})
        # equal and opposite means gain per log point = minus loss per log point
        same = fit.t_test(np.r_[1 / np.log(1.1), -1 / np.log(0.9), np.zeros(x.shape[1] - 2)]).pvalue
        for term in ("gain", "loss"):
            low, high = fit.conf_int().loc[term]
            out.append({"outcome": y, "term": term, "effect": fit.params[term], "low": low, "high": high, "p": fit.pvalues[term],
                        "p_equal_and_opposite": float(same), "rows": len(q), "countries": q.code.nunique()})
    return out


def who_carries_it(d):
    """Exploratory. Starting services and ties against the later change in negative feelings.
    Income growth, starting income, the starting level and region are held fixed."""
    start = d[d.year.between(2005, 2010)].groupby("code")[["public_health_spend", "corruption_control", "social_support"]].mean()
    z = (start - start.mean()) / start.std()
    out = []
    for y in ["negative_affect", "life_satisfaction", "log_suicide"]:
        c = changes(d, y).merge(pd.DataFrame({"services": z[["public_health_spend", "corruption_control"]].mean(axis=1),
                                              "ties": z.social_support}), left_on="code", right_index=True).dropna()
        c["rate"], c["growth"] = c.dy / c.span * 10, c.dx / c.span * 10
        for name, xs in (("alone", ["services", "ties"]), ("with income", ["services", "ties", "growth", "start_income"]),
                         ("with income, start level and region", ["services", "ties", "growth", "start_income", "start", "region"])):
            x = c[[v for v in xs if v != "region"]]
            if "region" in xs:
                x = pd.concat([x, pd.get_dummies(c.region, drop_first=True, dtype=float)], axis=1)
            fit = sm.OLS(c.rate, sm.add_constant(x)).fit(cov_type="HC3")
            for term in ("services", "ties"):
                low, high = fit.conf_int().loc[term]
                out.append({"outcome": y, "model": name, "term": term, "effect": fit.params[term], "low": low, "high": high,
                            "p": fit.pvalues[term], "countries": len(c)})
    return out


def main():
    RESULTS.mkdir(exist_ok=True)
    d = load()
    found = {"main": main_table, "checks": checks, "strain": strain, "strain_surveyed": strain_surveyed, "strain_joint": strain_joint, "by_income": by_income,
             "paradox": paradox, "long_full": long_full, "groups": groups, "shared_trend": shared_trend, "trend_checks": trend_checks, "own_trends": own_trends,
             "good_and_bad_years": good_and_bad_years, "who_carries_it": who_carries_it, "trends": world_trends}
    results = {}
    for name, f in found.items():
        results[name] = f(d)
        pd.DataFrame(results[name]).to_csv(RESULTS / f"{name}.csv", index=False)
    (RESULTS / "results.json").write_text(json.dumps(results, indent=1, default=float))
    pd.set_option("display.width", 220, "display.max_columns", 30, "display.max_rows", 200, "display.float_format", "{:.3f}".format)
    for name, r in results.items():
        if name != "trends":
            print(f"\n== {name}\n{pd.DataFrame(r).to_string(index=False)}")
    t = pd.DataFrame(results["trends"])
    print("\n== trends\n", t[t.year.isin([2000, 2006, 2010, 2015, 2019, 2021, 2023])].to_string(index=False))


if __name__ == "__main__":
    main()
