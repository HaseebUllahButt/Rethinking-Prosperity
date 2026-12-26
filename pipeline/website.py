"""Write the data and the text of the website's 23 slides.

    python pipeline/website.py ../DV-Project/public/site.json

Every number in a slide's text is calculated here from data/panel.csv and results/.
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

import analyse

ROOT = Path(__file__).resolve().parent.parent
RICH = ["High income", "Upper middle income", "Lower middle income", "Low income"]
SHORT = {"Korea, Rep.": "South Korea", "Russian Federation": "Russia", "Iran, Islamic Rep.": "Iran", "Egypt, Arab Rep.": "Egypt",
         "Congo, Dem. Rep.": "DR Congo", "Congo, Rep.": "Congo", "Venezuela, RB": "Venezuela", "Yemen, Rep.": "Yemen",
         "Hong Kong SAR, China": "Hong Kong", "Macao SAR, China": "Macao", "Syrian Arab Republic": "Syria", "Slovak Republic": "Slovakia",
         "Kyrgyz Republic": "Kyrgyzstan", "Lao PDR": "Laos", "Gambia, The": "Gambia", "Bahamas, The": "Bahamas", "Viet Nam": "Vietnam",
         "Micronesia, Fed. Sts.": "Micronesia", "Korea, Dem. People's Rep.": "North Korea", "Puerto Rico (US)": "Puerto Rico"}

d = analyse.load()
d["country"] = d.country.replace(SHORT)
R = json.loads((ROOT / "results" / "results.json").read_text())
info = d.drop_duplicates("code").set_index("code")[["country", "region", "income_group"]]
slides = []


def row(table, **keys):
    return next(r for r in R[table] if all(r[k] == v for k, v in keys.items()))


def clean(v, digits=4):
    return None if v is None or pd.isna(v) else float(f"{float(v):.{digits}g}")


def slide(title, description, insights, *views):
    slides.append({"title": title, "description": description, "insights": insights, "views": list(views)})


def latest(*columns, first=2017, last=2024):
    """Average of recent years for each country."""
    return d[d.year.between(first, last)].groupby("code")[list(columns)].mean().dropna().join(info)


def weighted(column, first, last, codes=None):
    """Population-weighted average over the same countries in every year. Returns the series, number of countries and share of people."""
    s = d[d.year.between(first, last)]
    s = s if codes is None else s[s.code.isin(codes)]
    v, p = (s.pivot(index="year", columns="code", values=c) for c in (column, "population"))
    ok = v.notna().all() & p.notna().all()
    v, p = v.loc[:, ok], p.loc[:, ok]
    everyone = s[s.year == last].population.sum()
    return (v * p).sum(axis=1) / p.sum(axis=1), int(ok.sum()), p.loc[last].sum() / everyone


def line(name, series, y, **more):
    years = sorted(set().union(*[s.index for _, s in series]))
    return {"name": name, "type": "line", "x": [int(t) for t in years], "y": y,
            "series": [{"name": n, "values": [clean(s.get(t)) for t in years]} for n, s in series], **more}


def scatter(name, t, x, y, xlabel, ylabel, group=None, **more):
    points = [{"n": r.country, "x": clean(getattr(r, x)), "y": clean(getattr(r, y)), **({"g": getattr(r, group)} if group else {})}
              for r in t.reset_index().itertuples()]
    return {"name": name, "type": "scatter", "points": points, "xLabel": xlabel, "yLabel": ylabel, **more}


def bars(name, items, xlabel, **more):
    return {"name": name, "type": "bars", "xLabel": xlabel, **more,
            "items": [{"n": i[0], "v": clean(i[1]), **({"low": clean(i[2]), "high": clean(i[3])} if len(i) > 2 else {})} for i in items]}


def histogram(name, values, start, step, xlabel):
    edges = np.arange(start, max(values) + step, step)
    counts, _ = np.histogram(values, edges)
    assert counts.sum() == len(values), name
    return {"name": name, "type": "histogram", "bins": [f"{a:g} to {b:g}" for a, b in zip(edges, edges[1:])], "counts": counts.tolist(), "xLabel": xlabel}


def money(v):
    return f"${v:,.0f}"


def two_groups(t):
    return t.assign(group=np.where(t.income_group == "High income", "High income", "Other countries"))


def build():
    # 1 income
    gdp, n, share = weighted("gdp_pc_maddison", 1960, 2022)
    slide("Income Per Person Since 1960", "Average income per person, in 2011 international dollars.",
          [f"Income per person grew {gdp[2022] / gdp[1960]:.1f} times, from {money(gdp[1960])} to {money(gdp[2022])}",
           f"It dropped in 2009 and 2020" if gdp[2009] < gdp[2008] and gdp[2020] < gdp[2019] else "Growth slowed in 2009 and 2020",
           f"The same {n} countries are counted in every year"],
          line("World", [("World", gdp)], "Dollars per person"))

    # 2 income groups
    groups = [(g, weighted("gdp_pc_ppp", 2000, 2023, info.index[info.income_group == g])) for g in RICH]
    first, last = (groups[0][1][0][t] / groups[3][1][0][t] for t in (2000, 2023))
    slide("Income by Country Group", "Average income per person in today's World Bank groups, in constant international dollars.",
          [f"People in high income countries earn {last:.0f} times as much as people in low income countries",
           f"In 2000 the gap was {first:.0f} times",
           f"Upper middle income countries grew the most: {groups[1][1][0][2023] / groups[1][1][0][2000]:.1f} times"
           if max(groups, key=lambda g: g[1][0][2023] / g[1][0][2000])[0] == RICH[1] else "Growth differed widely between groups"],
          line("Income groups", [(f"{g} ({s[1]})", s[0]) for g, s in groups], "Dollars per person"))

    # 3 urban map
    u = d[d.year.between(1960, 2024)].pivot(index="year", columns="code", values="urban_share")
    world, n, _ = weighted("urban_share", 1960, 2024)
    slide("Urbanization Through Time", "Share of people who live in towns and cities.",
          [f"{world[1960]:.0f}% of people lived in urban areas in 1960. It was {world[2024]:.0f}% in 2024",
           f"China went from {u.CHN[1960]:.0f}% to {u.CHN[2024]:.0f}%", f"South Korea went from {u.KOR[1960]:.0f}% to {u.KOR[2024]:.0f}%"],
          {"name": "Urban share", "type": "map", "years": [int(y) for y in u.index],
           "values": {c: [clean(v, 3) for v in u[c]] for c in u}, "names": info.country.reindex(u.columns).to_dict()})

    # 4 development
    views, ends = [], {}
    for column, name, unit, a, b in (("life_expectancy", "Life expectancy", "Years", 1960, 2023), ("infant_mortality", "Infant deaths", "Per 1,000 births", 1990, 2023),
                                     ("fertility", "Births per woman", "Births per woman", 1960, 2023), ("internet_users", "Internet users", "Percent of people", 2005, 2022)):
        s, n, share = weighted(column, a, b)
        ends[column] = (s.iloc[0], s.iloc[-1], a, b)
        views.append(line(name, [(f"{n} countries", s)], unit))
    slide("Global Development", "World averages over the same countries in every year.",
          [f"Life expectancy rose from {ends['life_expectancy'][0]:.0f} to {ends['life_expectancy'][1]:.0f} years since 1960",
           f"Infant deaths fell from {ends['infant_mortality'][0]:.0f} to {ends['infant_mortality'][1]:.0f} per 1,000 births since 1990",
           f"Births per woman fell from {ends['fertility'][0]:.1f} to {ends['fertility'][1]:.1f} since 1960"], *views)

    # 5 correlations
    names = {"log_gdp": "Income", "life_expectancy": "Life expectancy", "life_satisfaction": "Life satisfaction", "social_support": "Social support",
             "negative_affect": "Negative feelings", "suicide": "Suicide", "trust": "Trust", "gini": "Inequality", "wealth_top10": "Top 10% wealth",
             "unemployment": "Unemployment", "fertility": "Fertility", "public_health_spend": "Health spending", "corruption_control": "Low corruption", "urban_share": "Urban share"}
    m = d[d.year.between(2015, 2023)].groupby("code")[list(names)].mean()
    c, pairs = m.corr(min_periods=30), m.notna().astype(int).T @ m.notna().astype(int)
    slide("Correlation Matrix", "How country averages move together, 2015 to 2023. Correlation does not show cause.",
          [f"Income goes with life satisfaction ({c.log_gdp.life_satisfaction:.2f}) and social support ({c.log_gdp.social_support:.2f})",
           f"Social support goes with fewer negative feelings ({c.social_support.negative_affect:.2f})",
           f"Suicide has only a weak link with income ({c.log_gdp.suicide:.2f})"],
          {"name": "Matrix", "type": "matrix", "labels": list(names.values()), "r": [[clean(v, 2) for v in r] for r in c.to_numpy()], "n": pairs.to_numpy().tolist()})

    # 6 suicide
    t = latest("gdp_pc_ppp", "suicide", first=2019, last=2023)
    top = t.nlargest(3, "suicide")
    r = np.corrcoef(np.log(t.gdp_pc_ppp), t.suicide)[0, 1]
    w = row("main", outcome="log_suicide", test="within")
    slide("Wealth vs Suicide", "Suicides per 100,000 people and income per person, 2019 to 2023 average.",
          [f"Across {len(t)} countries the link is weak (r = {r:.2f})", f"Highest: {', '.join(top.country)}",
           f"Inside a country, doubling income goes with about {-w['effect']:.0f}% fewer suicides"],
          scatter("Countries", t, "gdp_pc_ppp", "suicide", "Income per person (log scale)", "Suicides per 100,000", logX=True, trend=True, yMin=0))

    # 7 life satisfaction
    t = latest("life_satisfaction", first=2021, last=2023)
    slide("Life Satisfaction", "How people rate their own life from 0 to 10, 2021 to 2023 average.",
          [f"The middle country scores {t.life_satisfaction.median():.1f}", f"Highest: {', '.join(t.nlargest(3, 'life_satisfaction').country)}",
           f"Lowest: {', '.join(t.nsmallest(3, 'life_satisfaction').country)}"],
          histogram("Countries", t.life_satisfaction, 1, 0.5, "Life satisfaction"))

    # 8 living alone
    s = d.dropna(subset=["one_person_households", "gdp_pc_ppp"]).sort_values("year").groupby("code").tail(1)
    s = s[s.year >= 2005]
    r = np.corrcoef(np.log(s.gdp_pc_ppp), s.one_person_households)[0, 1]
    slide("Living Alone vs Wealth", "Share of homes with one person, from each country's latest survey since 2005.",
          [f"Richer countries have more people who live alone (r = {r:.2f}, {len(s)} countries)",
           f"Highest: {', '.join(f'{x.country} ({x.one_person_households:.0f}%)' for x in s.nlargest(3, 'one_person_households').itertuples())}",
           "Living alone is not the same as being lonely"],
          scatter("Countries", s, "gdp_pc_ppp", "one_person_households", "Income per person (log scale)", "One-person homes (%)", logX=True, trend=True, yMin=0))

    # 9 who grew
    a, b = (d[d.year == y].set_index("code") for y in (2000, 2023))
    big = b.index[b.population > 1e6]
    g = (100 * (b.gdp_pc_ppp / a.gdp_pc_ppp - 1)).reindex(big).dropna()
    total = (b.gdp_pc_ppp * b.population / 1e12).dropna()
    name = info.country
    slide("Growth and Economy Size", "Countries with more than one million people.",
          [f"Income per person grew by {g.median():.0f}% in the middle country between 2000 and 2023",
           f"It fell in {int((g < 0).sum())} of {len(g)} countries", f"The largest economy by buying power is {name[total.idxmax()]}"],
          bars("Fastest growth", [(name[k], v) for k, v in g.nlargest(15).items()], "Growth in income per person, 2000 to 2023 (%)"),
          bars("Slowest growth", [(name[k], v) for k, v in g.nsmallest(15).items()], "Growth in income per person, 2000 to 2023 (%)"),
          bars("Income per person", [(name[k], v) for k, v in b.gdp_pc_ppp.reindex(big).nlargest(15).items()], "Dollars per person, 2023"),
          bars("Total economy", [(name[k], v) for k, v in total.nlargest(15).items()], "Trillion dollars by buying power, 2023"))

    # 10 country groups
    k = pd.read_csv(ROOT / "results" / "group_members.csv").set_index("code").join(info)
    z = lambda v: (v - v.mean()) / v.std()  # noqa: E731
    k["services"] = (z(k.public_health_spend) + z(k.corruption_control)) / 2
    order = ["Strong services, strong ties", "Strong services, weak ties", "Weak services, strong ties", "Weak services, weak ties"]
    size = k.group.value_counts()
    rr = k.services.corr(k.social_support)
    slide("Four Country Groups", "Countries by public services and social ties in 2000 to 2010. Each group starts at the middle country.",
          [f"{size[order[0]]} countries were strong on both and {size[order[3]]} were weak on both",
           f"Services and ties usually go together (r = {rr:.2f})", f"{size[order[1]] + size[order[2]]} countries were strong on only one"],
          scatter("Groups", k, "services", "social_support", "Public services score", "Has someone to count on (%)", group="group", groups=order))

    # 11, 12 Nordics
    nordic = {"DNK": "Denmark", "FIN": "Finland", "ISL": "Iceland", "NOR": "Norway", "SWE": "Sweden"}

    def nordics(column, first, last):
        return [(v, d[(d.code == c) & d.year.between(first, last)].dropna(subset=[column]).set_index("year")[column]) for c, v in nordic.items()]
    s = nordics("social_support", 2008, 2023)
    low, high = min(v.min() for _, v in s), max(v.max() for _, v in s)
    slide("Social Support in the Nordics", "Share of people who have someone to count on.",
          [f"Every survey since 2008 is between {low:.0f}% and {high:.0f}%", "There is no clear fall while income grew",
           f"The average country is at {latest('social_support', first=2021, last=2023).social_support.mean():.0f}%"],
          line("Nordics", s, "Has someone to count on (%)"))
    s, h = nordics("share_65_plus", 1990, 2023), nordics("public_health_spend", 2000, 2023)
    old = {n_: v for n_, v in s}
    slide("Ageing in the Nordics", "Share of people aged 65 or more, and public spending on health.",
          [f"Finland went from {old['Finland'][1990]:.0f}% to {old['Finland'][2023]:.0f}% aged 65 or more",
           f"Public health spending rose in {sum(v.iloc[-1] > v.iloc[0] for _, v in h)} of 5 countries since 2000"],
          line("Aged 65 or more", s, "Percent of people"), line("Public health spending", h, "Percent of GDP"))

    # 13 fertility
    f = b.fertility.reindex(big).dropna()
    slide("The Lowest Birth Rates", "Births per woman in 2023, countries with more than one million people.",
          [f"{name[f.idxmin()]} is lowest at {f.min():.2f}", f"{int((f < 2.1).sum())} of {len(f)} countries are below 2.1, the level that keeps a population stable",
           "Low birth rates appear in rich and middle income countries"],
          bars("Lowest", [(name[c_], v) for c_, v in f.nsmallest(15).items()], "Births per woman"))

    # 14 growth against distress
    c = analyse.changes(d, "negative_affect")
    c["x"], c["y"] = 100 * (np.exp(c.dx / c.span * 10) - 1), c.dy / c.span * 10
    p = row("paradox", outcome="negative_affect")
    assert (c.dx > 0).sum() == p["grew"]
    slide("Growth and Distress", "Each country's income growth and change in worry, sadness and anger, per ten years.",
          [f"Income grew in {p['grew']} of {p['countries']} countries", f"Negative feelings rose in {p['grew_and_worse']} of those {p['grew']}",
           f"They also rose in {p['shrank_and_worse']} of the {p['shrank']} countries whose income fell"],
          scatter("Countries", two_groups(c), "x", "y", "Income growth per ten years (%)", "Change in negative feelings (points)", group="group",
                  groups=["High income", "Other countries"], zero=True))

    # 15 fertility trends
    pick = ["BGD", "BRA", "CHN", "IND", "KEN", "KOR", "NGA", "PAK"]
    s = [(name[x], d[(d.code == x) & d.year.between(1990, 2023)].set_index("year").fertility) for x in pick]
    below = sum(v[2023] < 2.1 for _, v in s)
    slide("Birth Rate Trends", "Births per woman since 1990. The dashed line is 2.1.",
          [f"All {len(s)} countries fell" if all(v[2023] < v[1990] for _, v in s) else "Most countries fell", f"{below} of {len(s)} are now below 2.1",
           f"Nigeria went from {dict(s)['Nigeria'][1990]:.1f} to {dict(s)['Nigeria'][2023]:.1f}"],
          line("Births per woman", s, "Births per woman", ref=2.1))

    # 16 distributions
    v = latest("social_support", "negative_affect", first=2021, last=2023)
    i, su, gi = latest("gdp_pc_ppp"), latest("suicide"), latest("gini")
    slide("Distribution of Key Indicators", "How many countries fall in each range, average of recent years.",
          [f"The middle country has an income of {money(i.gdp_pc_ppp.median())} per person", f"Its suicide rate is {su.suicide.median():.0f} per 100,000",
           f"Its share of people with someone to count on is {v.social_support.median():.0f}%"],
          histogram("Income per person (thousand dollars)", i.gdp_pc_ppp / 1000, 0, 10, "Thousand dollars per person"),
          histogram("Suicide rate", su.suicide, 0, 3, "Suicides per 100,000"),
          histogram("Social support", v.social_support, 20, 5, "Has someone to count on (%)"),
          histogram("Negative feelings", v.negative_affect, 10, 5, "Felt worry, sadness, anger (average, %)"),
          histogram("Income inequality", gi.gini, 20, 3, "Gini index"))

    # 17 profiles
    want = {"gdp_pc_ppp": "Income", "life_satisfaction": "Life satisfaction", "social_support": "Social support", "trust": "Trust",
            "life_expectancy": "Life expectancy", "negative_affect": "Few negative feelings", "suicide": "Low suicide"}
    rank = 100 * d[d.year.between(2017, 2023)].groupby("code")[list(want)].mean().rank(pct=True)
    rank[["negative_affect", "suicide"]] = 100 - rank[["negative_affect", "suicide"]]
    chosen = rank.loc[["USA", "KOR", "PAK", "BRA"]]
    assert chosen.notna().all().all()
    slide("Country Profiles", "Place among all countries on seven measures. 100 is best.",
          [f"South Korea is ahead of {chosen.gdp_pc_ppp.KOR:.0f}% of countries on income and {chosen.suicide.KOR:.0f}% on low suicide",
           f"Brazil is ahead of {chosen.trust.BRA:.0f}% on trust", f"The United States is ahead of {chosen.gdp_pc_ppp.USA:.0f}% on income and {chosen.negative_affect.USA:.0f}% on few negative feelings"],
          {"name": "Profiles", "type": "radar", "labels": list(want.values()), "series": [{"name": name[x], "values": [clean(q, 3) for q in r]} for x, r in zip(chosen.index, chosen.to_numpy())]})

    # 18 inequality
    t = latest("gini", "wealth_top10")
    t["wealth"] = 100 * t.wealth_top10
    slide("Income and Wealth Inequality", "Income inequality and the share of wealth held by the richest 10%.",
          [f"The richest 10% hold {t.wealth.median():.0f}% of wealth in the middle country", f"The two kinds of inequality go together (r = {t.gini.corr(t.wealth):.2f}, {len(t)} countries)",
           f"Highest wealth share: {', '.join(t.nlargest(3, 'wealth').country)}"],
          scatter("Countries", t, "gini", "wealth", "Income inequality (Gini index)", "Wealth of richest 10% (%)", trend=True))

    # 19 the shift over time
    s = pd.read_csv(ROOT / "results" / "fig2_series.csv")
    views, get = [], {}
    for y, n_, lab in (("negative_affect", "Negative feelings", "Felt worry, sadness, anger (average, %)"), ("social_support", "Social support", "Has someone to count on (%)")):
        q = s[s.outcome == y]
        series = [(f"{g_} ({x.countries.iloc[0]})", x.set_index("year")["mean"]) for g_, x in q.groupby("group")]
        get[y] = {g_: x.set_index("year")["mean"] for g_, x in q.groupby("group")}
        views.append(line(n_, series, lab))
    ne, so = get["negative_affect"], get["social_support"]
    slide("Daily Distress Is Rising", "The same countries in every year.",
          [f"Outside rich countries, negative feelings rose from {ne['Other countries'][2008]:.0f}% to {ne['Other countries'][2023]:.0f}%",
           f"In rich countries they went from {ne['High income'][2008]:.0f}% to {ne['High income'][2023]:.0f}%",
           f"Social support stayed almost flat while income grew"], *views)

    # 20 debt
    t = latest("gdp_pc_ppp", "household_debt", first=2021)
    slide("Household Debt vs Income", "What households owe, as a percent of the economy.",
          [f"Highest: {', '.join(f'{x.country} ({x.household_debt:.0f}%)' for x in t.nlargest(3, 'household_debt').itertuples())}",
           f"Richer countries owe more (r = {np.corrcoef(np.log(t.gdp_pc_ppp), t.household_debt)[0, 1]:.2f}, {len(t)} countries)",
           "Inside countries, rising debt showed no clear link with any wellbeing measure"],
          scatter("Countries", t, "gdp_pc_ppp", "household_debt", "Income per person (log scale)", "Household debt (% of GDP)", logX=True, trend=True, yMin=0))
    assert all(x["q"] >= 0.05 for x in R["strain"] if x["strain"] == "household_debt")

    # 21 groups compared
    def grouped(y, label, unit):
        rows = {x["group"]: x for x in R["groups"] if x["outcome"] == y}
        return bars(label, [(f"{g_} ({rows[g_]['countries']})", rows[g_]["change_per_decade"], rows[g_]["low"], rows[g_]["high"]) for g_ in order], unit)
    q = {x["group"]: x["change_per_decade"] for x in R["groups"] if x["outcome"] == "negative_affect"}
    slide("What Changed in Each Group", "Change per ten years. Lines show the 95% range.",
          [f"Negative feelings rose {q[order[3]]:.1f} points where services and ties started weak", f"They rose {q[order[0]]:.1f} points where both started strong"],
          grouped("negative_affect", "Negative feelings", "Points per ten years"), grouped("life_satisfaction", "Life satisfaction", "Points per ten years"),
          grouped("log_suicide", "Suicide rate", "Percent per ten years"))

    # 22 richer years
    e = {y: row("main", outcome=y, test="within") for y in ("log_suicide", "life_satisfaction", "social_support", "trust", "negative_affect")}
    one = lambda y, n_, unit: bars(n_, [(lab, *(row("main", outcome=y, test=t_)[q_] for q_ in ("effect", "low", "high")))  # noqa: E731
                                        for t_, lab in (("between", "Between countries"), ("within", "Inside a country"), ("long_change", "Long change"))], unit)
    slide("Richer Years Are Better Years", "What goes with a doubling of income. Lines show the 95% range.",
          [f"Life satisfaction is {e['life_satisfaction']['effect']:.2f} points higher inside a country", f"Social support is {e['social_support']['effect']:.1f} points higher",
           "Trust shows no clear change inside a country"],
          one("life_satisfaction", "Life satisfaction", "Points, 0 to 10"), one("social_support", "Social support", "Percentage points"),
          one("negative_affect", "Negative feelings", "Percentage points"), one("log_suicide", "Suicide rate", "Percent"), one("trust", "Trust", "Percentage points"))
    assert e["trust"]["q"] > 0.05

    # 23 strain
    kinds = {"unemployment": "Unemployment", "log_house_price": "House price to income", "household_debt": "Household debt", "gini": "Income inequality", "wealth_top10": "Top 10% wealth share"}
    st = lambda y, n_, unit: bars(n_, [(lab, *(row("strain", outcome=y, strain=s_)[q_] for q_ in ("effect", "low", "high"))) for s_, lab in kinds.items()], unit)  # noqa: E731
    slide("Which Strains Matter", "A typical rise in each strain at the same income. Lines show the 95% range.",
          ["Unemployment goes with worse results on four of five measures", "Rising house prices go with lower life satisfaction and less social support",
           "Debt and income inequality showed no clear link"],
          st("negative_affect", "Negative feelings", "Percentage points"), st("life_satisfaction", "Life satisfaction", "Points, 0 to 10"),
          st("social_support", "Social support", "Percentage points"), st("log_suicide", "Suicide rate", "Percent"), st("trust", "Trust", "Percentage points"))
    hits = {s_: {x["outcome"] for x in R["strain"] if x["strain"] == s_ and x["q"] < 0.05} for s_ in kinds}
    assert len(hits["unemployment"]) == 4 and hits["log_house_price"] == {"life_satisfaction", "social_support"} and not hits["gini"]


if __name__ == "__main__":
    build()
    assert len(slides) == 23
    numeric = pd.read_csv(ROOT / "data" / "raw" / "WPP2024_Demographic_Indicators_Medium.csv.gz", usecols=["LocID", "ISO3_code"]).dropna().drop_duplicates()
    out = {"slides": slides, "mapCodes": {f"{int(k):03}": v for k, v in zip(numeric.LocID, numeric.ISO3_code)}, "countries": int(d.code.nunique()),
           "distress": {k: row("paradox", outcome="negative_affect")[k] for k in ("grew", "grew_and_worse")}}
    text = json.dumps(out, separators=(",", ":"), allow_nan=False)
    Path(sys.argv[1]).write_text(text)
    print(f"{len(text) / 1000:.0f} kB")
    for i, s in enumerate(slides, 1):
        print(i, s["title"], "|", " / ".join(s["insights"]))
