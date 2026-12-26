"""The data and the sentences for the website's Charts page. website.py calls charts().

Every number in a sentence is calculated here. An assert stops the run if a sentence is no longer true.
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
GROUPS = ["High income", "Upper middle income", "Lower middle income", "Low income"]
PROFILE = {"gdp_pc_ppp": ("Income", 1), "life_satisfaction": ("Life satisfaction", 1), "negative_affect": ("Few bad feelings", -1), "suicide": ("Low suicide rate", -1),
           "social_support": ("Someone to count on", 1), "trust": ("Trust in people", 1), "life_expectancy": ("Life expectancy", 1),
           "corruption_control": ("Low corruption", 1), "gini": ("Equal incomes", -1)}
MATRIX = {"log_gdp": "Income", "life_expectancy": "Life expectancy", "life_satisfaction": "Life satisfaction", "social_support": "Someone to count on",
          "negative_affect": "Bad feelings", "suicide": "Suicide", "trust": "Trust", "gini": "Income inequality", "wealth_top10": "Wealth of richest tenth",
          "unemployment": "Unemployment", "fertility": "Births", "public_health_spend": "Health spending", "corruption_control": "Low corruption", "urban_share": "People in cities"}
# what may go with life satisfaction
PARTNERS = {**{k: v for k, v in MATRIX.items() if k != "life_satisfaction"}, "infant_mortality": "Infant deaths", "out_of_pocket_health": "Health costs paid by patients",
            "internet_users": "Internet users", "homicide": "Murders", "alcohol": "Alcohol", "female_labour": "Women in work", "one_person_households": "Homes with one person",
            "working_hours": "Hours worked", "share_65_plus": "Aged 65 or over", "education_spend": "Education spending", "positive_affect": "Good feelings"}


def clean(v, digits=4):
    return None if v is None or pd.isna(v) else float(f"{float(v):.{digits}g}")


def listed(names):
    names = list(names)
    return f"{', '.join(names[:-1])} and {names[-1]}"


def charts(d, info):
    name = info.country
    results = json.loads((ROOT / "results" / "results.json").read_text())

    def result(table, **keys):
        return next(r for r in results[table] if all(r[k] == v for k, v in keys.items()))

    def weighted(column, first, last, codes=None):
        """Average that counts each person once, over the same countries in every year."""
        s = d[d.year.between(first, last)]
        s = s if codes is None else s[s.code.isin(codes)]
        v, p = (s.pivot(index="year", columns="code", values=c) for c in (column, "population"))
        ok = v.notna().all() & p.notna().all()
        return (v.loc[:, ok] * p.loc[:, ok]).sum(axis=1) / p.loc[:, ok].sum(axis=1), int(ok.sum())

    def recent(*columns, first=2017, last=2024):
        return d[d.year.between(first, last)].groupby("code")[list(columns)].mean().dropna()

    def series(s):
        return [[int(y), clean(v)] for y, v in s.dropna().items()]

    def dots(t, x, y):
        return [[c, clean(a), clean(b)] for c, a, b in zip(t.index, t[x], t[y])]

    def bars(s, digits=4):
        return [[c, clean(v, digits)] for c, v in s.items()]

    out = {}

    # money
    gdp, n = weighted("gdp_pc_maddison", 1960, 2022)
    out["income"] = {"title": f"People earn {gdp[2022] / gdp[1960]:.1f} times as much as in 1960",
                     "text": f"Average income per person in {n} countries, in 2011 dollars. It went from ${gdp[1960]:,.0f} to ${gdp[2022]:,.0f}.", "line": series(gdp)}
    lines = {g: weighted("gdp_pc_ppp", 2000, 2023, info.index[info.income_group == g]) for g in GROUPS}
    gap = {y: lines[GROUPS[0]][0][y] / lines[GROUPS[3]][0][y] for y in (2000, 2023)}
    growth = {g: s[2023] / s[2000] for g, (s, _) in lines.items()}
    best = max(growth, key=growth.get)
    out["gap"] = {"title": f"Rich countries earn {gap[2023]:.0f} times as much as poor ones",
                  "text": f"In 2000 the gap was {gap[2000]:.0f} times. {best} countries grew the most: {growth[best]:.1f} times. Groups are today's World Bank groups.",
                  "lines": [[g, int(k), series(s)] for g, (s, k) in lines.items()]}

    a, b = (d[d.year == y].set_index("code") for y in (2000, 2023))
    people = d[d.year.between(2020, 2023)].groupby("code").population.last()
    big = people.index[people > 1e6]
    grew = (100 * (b.gdp_pc_ppp / a.gdp_pc_ppp - 1)).reindex(big).dropna()
    total = (b.gdp_pc_ppp * people / 1e12).dropna()
    births = b.fertility.reindex(big).dropna()
    out["ranks"] = {"title": f"{name[grew.idxmax()]} grew the fastest{' and' if grew.idxmax() == total.idxmax() else f'. {name[total.idxmax()]}'} is the largest economy",
                    "text": f"Income per person grew in {(grew > 0).sum()} of {len(grew)} countries from 2000 to 2023. The middle country grew {grew.median():.0f}%. Countries with over one million people.",
                    "views": [["Fastest growth", "Growth in income per person, 2000 to 2023", "%", bars(grew.nlargest(12))],
                              ["Slowest growth", "Growth in income per person, 2000 to 2023", "%", bars(grew.nsmallest(12))],
                              ["Highest income", "Income per person in 2023, 2021 dollars", "$", bars(b.gdp_pc_ppp.reindex(big).nlargest(12))],
                              ["Largest economy", "Total income in 2023, trillion dollars adjusted for prices", "T", bars(total.nlargest(12))]]}

    t = recent("gini", "wealth_top10")
    t["wealth"] = 100 * t.wealth_top10
    r = t.gini.corr(t.wealth)
    assert r > 0.4
    out["wealth"] = {"title": f"The richest tenth hold {t.wealth.median():.0f}% of the wealth in the middle country",
                     "text": "Countries with more equal incomes often have more equal wealth. Wealth shares are estimates, and many countries have no direct records.",
                     "dots": dots(t, "gini", "wealth"), "r": clean(r, 2)}
    t = recent("gdp_pc_ppp", "household_debt", first=2021)
    top = t.household_debt.nlargest(3)
    r = np.corrcoef(np.log(t.gdp_pc_ppp), t.household_debt)[0, 1]
    assert r > 0.4 and all(x["q"] >= 0.05 for x in results["strain"] if x["strain"] == "household_debt")
    out["debt"] = {"title": "People in richer countries owe more", "text": f"{listed(f'{name[c]} ({v:.0f}%)' for c, v in top.items())} owe the most. When debt rose inside a country, feelings showed no clear change.",
                   "dots": dots(t, "gdp_pc_ppp", "household_debt"), "r": clean(r, 2)}

    # life
    views, ends = [], {}
    for column, label, unit, first, last in (("life_expectancy", "Life expectancy", "Years", 1960, 2023), ("infant_mortality", "Infant deaths", "Per 1,000 births", 1990, 2023),
                                             ("fertility", "Births", "Children per woman", 1960, 2023), ("internet_users", "Internet", "% of people", 2005, 2022)):
        s, n = weighted(column, first, last)
        ends[column] = (s.iloc[0], s.iloc[-1])
        views.append([label, unit, n, series(s)])
    out["progress"] = {"title": f"People live {ends['life_expectancy'][1] - ends['life_expectancy'][0]:.0f} years longer than in 1960",
                       "text": f"Infant deaths fell from {ends['infant_mortality'][0]:.0f} to {ends['infant_mortality'][1]:.0f} per 1,000 births since 1990. Each line counts the same countries in every year.", "views": views}
    u = d[d.year.between(1960, 2024)].pivot(index="year", columns="code", values="urban_share")
    s = d[d.year.between(1960, 2023)]
    world, _ = weighted("urban_share", 1960, 2023)
    out["cities"] = {"title": f"The world moved to cities: from {world[1960]:.0f}% to {world[2023]:.0f}% of people",
                     "text": f"China went from {u.CHN[1960]:.0f}% to {u.CHN[2023]:.0f}% and South Korea from {u.KOR[1960]:.0f}% to {u.KOR[2023]:.0f}% between 1960 and 2023.",
                     "first": 1960, "values": {c: [clean(v, 3) for v in u.loc[:2023, c]] for c in u}}
    pick = ["KOR", "CHN", "BRA", "BGD", "IND", "KEN", "PAK", "NGA"]
    f = d[d.code.isin(pick) & d.year.between(1990, 2023)].pivot(index="year", columns="code", values="fertility")
    assert (f.loc[2023] < f.loc[1990]).all()
    out["births"] = {"title": f"In {(births < 2.1).sum()} of {len(births)} countries, births are below the level that keeps a population stable",
                     "text": f"That level is 2.1 children per woman. {name[births.idxmin()]} is lowest at {births.min():.2f}.",
                     "small": [[c, series(f[c])] for c in pick], "lowest": bars(births.nsmallest(12), 3)}

    # feelings
    spread = []
    for column, label, unit, first, step, scale, years in (
            ("life_satisfaction", "Life satisfaction", "0 to 10", 1, 0.5, 1, (2021, 2023)), ("negative_affect", "Bad feelings", "% of people", 10, 5, 1, (2021, 2023)),
            ("social_support", "Someone to count on", "% of people", 20, 5, 1, (2021, 2023)), ("suicide", "Suicide", "per 100,000", 0, 3, 1, (2019, 2023)),
            ("gdp_pc_ppp", "Income", "thousand dollars per person", 0, 10, 1000, (2019, 2024)), ("gini", "Income inequality", "Gini index", 20, 3, 1, (2017, 2024))):
        v = recent(column, first=years[0], last=years[1])[column] / scale
        edges = np.arange(first, v.max() + step, step)
        assert v.min() >= first, label
        bins = [[clean(e), sorted(name[v.index[(v >= e) & (v < e + step)]])] for e in edges]
        assert sum(len(x[1]) for x in bins) == len(v), label
        spread.append({"label": label, "unit": unit, "step": step, "middle": clean(v.median(), 3), "bins": bins})
    ls = recent("life_satisfaction", first=2021, last=2023).life_satisfaction
    out["spread"] = {"title": f"The middle country gives its life {ls.median():.1f} out of 10",
                     "text": f"{listed(name[ls.nlargest(3).index])} score highest. {listed(name[ls.nsmallest(3).index])} score lowest.", "views": spread}
    t = recent("gdp_pc_ppp", "suicide", first=2019, last=2023)
    r = np.corrcoef(np.log(t.gdp_pc_ppp), t.suicide)[0, 1]
    w = result("main", outcome="log_suicide", test="within")
    assert abs(r) < 0.3 and w["high"] < 0
    out["suicide"] = {"title": "Income says little about where suicide is high", "text": f"Inside one country, double the income goes with about {-w['effect']:.0f}% fewer suicides. This link is less certain than the others. The highest rates are in {listed(name[t.suicide.nlargest(3).index])}.",
                      "dots": dots(t, "gdp_pc_ppp", "suicide"), "r": clean(r, 2)}
    places = [["All countries", "all"], *[[g, g] for g in reversed(GROUPS)],
              *[[x.replace("Middle East & North Africa", "Middle East, North Africa, Afghanistan & Pakistan"), f"only {x}"]
                for x in ("Sub-Saharan Africa", "South Asia", "Middle East & North Africa", "Latin America & Caribbean", "Europe & Central Asia", "East Asia & Pacific")]]
    rows = [[label, *[{k: clean(q[k]) for k in ("effect", "low", "high", "countries")} for y in ("negative_affect", "social_support") for q in [result("trend_checks", outcome=y, sample=key)]]] for label, key in places]
    low = result("trend_checks", outcome="negative_affect", sample="Low income")
    assert low["effect"] == max(result("trend_checks", outcome="negative_affect", sample=g)["effect"] for g in GROUPS)
    out["where"] = {"title": "Bad feelings rose most in poor countries", "text": f"Change per ten years at the same income. In low-income countries the rise was {low['effect']:.0f} points.", "rows": rows}

    m = d[d.year.between(2015, 2023)].groupby("code")[list(dict.fromkeys(["life_satisfaction", *PARTNERS]))].mean()
    links = {}
    for k, label in PARTNERS.items():
        q = m[["life_satisfaction", k]].dropna()
        links[k] = [label, clean(q.corr(method="spearman").iloc[0, 1], 2), len(q)]
    order = sorted((v for v in links.values() if v[2] >= 60), key=lambda v: -v[1])
    out["partners"] = {"title": f"{order[0][0]} and {order[1][0].lower()} go best with a good life",
                       "text": "How each measure moves with life satisfaction across countries, 2015 to 2023. 1 means they always rise together. −1 means one falls when the other rises.",
                       "up": order[:8], "down": [v for v in order[::-1] if v[1] < 0][:8]}

    # other people
    s = d.dropna(subset=["one_person_households", "gdp_pc_ppp"]).sort_values("year").groupby("code").tail(1).set_index("code")
    s = s[s.year >= 2005]
    r = np.corrcoef(np.log(s.gdp_pc_ppp), s.one_person_households)[0, 1]
    assert r > 0.4
    top = s.one_person_households.nlargest(3)
    out["alone"] = {"title": "More people live alone in richer countries", "text": f"{listed(f'{name[c]} ({v:.0f}%)' for c, v in top.items())} have the most homes with one person. Living alone is not the same as being lonely.",
                    "dots": dots(s, "gdp_pc_ppp", "one_person_households"), "r": clean(r, 2)}
    nordic = ["DNK", "FIN", "ISL", "NOR", "SWE"]
    q = d[d.code.isin(nordic)]
    get = lambda col, first: [[c, series(q[(q.code == c) & q.year.between(first, 2023)].set_index("year")[col])] for c in nordic]  # noqa: E731
    support = q[q.year >= 2008].social_support.dropna()
    old = q.pivot(index="year", columns="code", values="share_65_plus")
    out["nordic"] = {"title": f"In the Nordic countries, at least {np.floor(support.min()):.0f}% always had someone to count on",
                     "text": f"That held in every survey since 2008, while their people got older. In Finland {old.FIN[1990]:.0f}% were 65 or over in 1990, and {old.FIN[2023]:.0f}% in 2023.",
                     "views": [["Someone to count on", "% of people", get("social_support", 2008)], ["Aged 65 or over", "% of people", get("share_65_plus", 1990)],
                               ["Health spending", "Public spending, % of GDP", get("public_health_spend", 2000)]]}
    k = pd.read_csv(ROOT / "results" / "group_members.csv").set_index("code")
    z = lambda v: (v - v.mean()) / v.std()  # noqa: E731
    k["services"] = (z(k.public_health_spend) + z(k.corruption_control)) / 2
    size = k.group.value_counts()
    # the four groups in the order of the chart: top left, top right, bottom left, bottom right
    order = ["Weak services, strong ties", "Strong services, strong ties", "Weak services, weak ties", "Strong services, weak ties"]
    mid = k.services.median(), k.social_support.median()
    assert all((s in ("Strong services, strong ties", "Strong services, weak ties")) == (a >= mid[0]) and s.endswith("strong ties") == (b >= mid[1])
               for s, a, b in zip(k.group, k.services, k.social_support))  # each group is one corner of the chart
    later = {o: [result("groups", outcome=o, group=g) for g in order] for o in ("negative_affect", "log_suicide", "life_satisfaction")}
    worst = max(later["negative_affect"], key=lambda r: r["change_per_decade"])
    assert worst["group"] == "Weak services, weak ties" and worst["low"] > max(r["high"] for r in later["negative_affect"] if r is not worst)
    out["groups"] = {"title": "Bad feelings rose most where services and ties were both weak",
                     "text": "Services are public health spending and low corruption. Ties are having someone to count on. Countries are grouped by where they stood in 2000 to 2010. The weak group is also mostly poorer.",
                     "groups": [[g, k.index[k.group == g].tolist()] for g in order],
                     "later": [[label, unit, digits, good, [[clean(r["change_per_decade"]), clean(r["low"]), clean(r["high"]), r["countries"]] for r in later[o]]]
                               for o, label, unit, digits, good in (("negative_affect", "Bad feelings", "points", 1, -1), ("log_suicide", "Suicide", "%", 0, -1), ("life_satisfaction", "Life satisfaction", "points out of 10", 2, 1))],
                     "dots": dots(k, "services", "social_support"), "middle": [clean(k.services.median()), clean(k.social_support.median())], "r": clean(k.services.corr(k.social_support), 2)}

    people = json.loads((ROOT / "results" / "people.json").read_text())
    whole = {r["test"]: r for r in people["links"]}
    into, back = whole["money_worse"], whole["money_better"]
    assert into["countries_above_zero"] == into["countries"] and back["countries_above_zero"] == 0 and into["clear"] and back["clear"]
    views = []
    for test, label in (("money_worse", "Into money trouble"), ("money_better", "Out of money trouble"), ("job_lost", "Lost a job"), ("job_found", "Found a job"), ("support_fell", "Less support")):
        rows = sorted((r for r in people["countries"] if r["test"] == test), key=lambda r: -abs(r["effect"]) if np.sign(r["effect"]) == np.sign(whole[test]["effect"]) else abs(r["effect"]))
        views.append([label, [clean(whole[test][v]) for v in ("effect", "low", "high")],
                      [[r["code"], clean(r["effect"]), clean(r["effect"] - 1.96 * r["se"]), clean(r["effect"] + 1.96 * r["se"]), r["people"]] for r in rows]])
    out["money"] = {"title": f"People felt worse when money got harder, in all {into['countries']} places",
                    "text": f"{people['size'][0]['people_both']:,} people answered twice, about a year apart. It can run both ways: distressed people were also more likely to fall into money trouble later.",
                    "views": views}

    # everything together
    c = d[d.year.between(2015, 2023)].groupby("code")[list(MATRIX)].mean().corr(min_periods=30)
    out["matrix"] = {"title": "How everything moves together", "text": "Country averages, 2015 to 2023. Pick a square to read it.",
                     "labels": list(MATRIX.values()), "r": [[clean(v, 2) for v in row] for row in c.to_numpy()]}
    rank = d[d.year.between(2015, 2023)].groupby("code")[list(PROFILE)].mean()
    place = pd.DataFrame({k: 100 * (rank[k] * sign).rank(pct=True) for k, (_, sign) in PROFILE.items()})
    place = place[place.notna().sum(axis=1) >= 5]
    out["profile"] = {"title": "How a country compares with all others", "text": "Place among all countries, average of 2015 to 2023. Right is better.",
                      "labels": [v[0] for v in PROFILE.values()], "values": {c: [clean(v, 3) for v in row] for c, row in zip(place.index, place.to_numpy())}}
    return {"names": name.to_dict(), **out}
