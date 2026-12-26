"""Write the data for the website.

    python pipeline/website.py ../Rethinking-Prosperity-Site/public/data

story.json   the numbers behind the story page (small, loaded first)
series.json  every measure by country and year from 1990 (loaded by the Countries and Explore pages)
charts.json  the Charts page (see charts.py)
panel.csv, paper.pdf   the downloads

Every number the site shows comes from data/panel.csv or results/.
"""
import json
import shutil
import sys
from pathlib import Path

import numpy as np
import pandas as pd

import analyse
from charts import charts

ROOT = Path(__file__).resolve().parent.parent
FIRST = 1990
SHORT = {"Korea, Rep.": "South Korea", "Russian Federation": "Russia", "Iran, Islamic Rep.": "Iran", "Egypt, Arab Rep.": "Egypt",
         "Congo, Dem. Rep.": "DR Congo", "Congo, Rep.": "Congo", "Venezuela, RB": "Venezuela", "Yemen, Rep.": "Yemen",
         "Hong Kong SAR, China": "Hong Kong", "Macao SAR, China": "Macao", "Syrian Arab Republic": "Syria", "Slovak Republic": "Slovakia",
         "Kyrgyz Republic": "Kyrgyzstan", "Lao PDR": "Laos", "Gambia, The": "Gambia", "Bahamas, The": "Bahamas", "Viet Nam": "Vietnam",
         "Micronesia, Fed. Sts.": "Micronesia", "Korea, Dem. People's Rep.": "North Korea", "Puerto Rico (US)": "Puerto Rico"}

GALLUP = "World Happiness Report 2024 (Gallup World Poll)"
WB = "World Bank"
WID = "World Inequality Database"
WVS = "World and European Values Surveys"
WHO = "WHO Global Health Observatory"
UN = "UN World Population Prospects 2024"

# key, topic, name, unit, digits, which direction is better (1 up, -1 down, 0 neither), source, multiply by
MEASURES = [
    ("negative_affect", "Feelings", "Bad feelings", "% of people who felt worry, sadness or anger, average", 0, -1, GALLUP, 1),
    ("life_satisfaction", "Feelings", "Life satisfaction", "from 0 to 10", 1, 1, GALLUP, 1),
    ("positive_affect", "Feelings", "Good feelings", "% of people who felt laughter or enjoyment, average", 0, 1, GALLUP, 1),
    ("happy", "Feelings", "Very or rather happy", "% of people, by survey round", 0, 1, WVS, 1),
    ("suicide", "Feelings", "Suicide rate", "per 100,000, age adjusted", 1, -1, WHO, 1),
    ("social_support", "Other people", "Has someone to count on", "% of people", 0, 1, GALLUP, 1),
    ("trust", "Other people", "Trusts most people", "% of people, by survey round", 0, 1, WVS, 1),
    ("one_person_households", "Other people", "Homes with one person", "% of homes", 0, 0, "UN and national statistics", 1),
    ("marriage_rate", "Other people", "Marriages", "per 1,000 people", 1, 0, "UN, OECD and Eurostat", 1),
    ("divorce_rate", "Other people", "Divorces", "per 1,000 people", 1, 0, "UN, OECD and Eurostat", 1),
    ("fertility", "Other people", "Children per woman", "", 1, 0, UN, 1),
    ("gdp_pc_ppp", "Money", "Income per person", "2021 dollars, adjusted for prices", 0, 1, WB, 1),
    ("unemployment", "Money", "Unemployment", "% of workers", 1, -1, WB, 1),
    ("house_price_to_income", "Money", "House prices against income", "index, long-run average is 100", 0, -1, "OECD", 1),
    ("household_debt", "Money", "Household debt", "% of GDP", 0, -1, "Bank for International Settlements", 1),
    ("gini", "Money", "Income inequality", "Gini index, 0 to 100", 0, -1, WB, 1),
    ("wealth_top10", "Money", "Wealth of the richest tenth", "% of all wealth", 0, -1, WID, 100),
    ("income_top10", "Money", "Income of the richest tenth", "% of all income", 0, -1, WID, 100),
    ("working_hours", "Money", "Hours worked", "per worker each year", 0, 0, "Penn World Table; Huberman and Minns", 1),
    ("life_expectancy", "Health and services", "Life expectancy", "years", 0, 1, UN, 1),
    ("infant_mortality", "Health and services", "Infant deaths", "per 1,000 births", 1, -1, WB, 1),
    ("public_health_spend", "Health and services", "Public health spending", "% of GDP", 1, 1, WB, 1),
    ("out_of_pocket_health", "Health and services", "Health costs paid by patients", "% of health spending", 0, -1, WB, 1),
    ("education_spend", "Health and services", "Public education spending", "% of GDP", 1, 1, WB, 1),
    ("hospital_beds", "Health and services", "Hospital beds", "per 1,000 people", 1, 1, WB, 1),
    ("alcohol", "Health and services", "Alcohol", "litres per adult each year", 1, -1, WB, 1),
    ("homicide", "Society", "Murders", "per 100,000 people", 1, -1, WB, 1),
    ("corruption_control", "Society", "Control of corruption", "from about -2.5 to 2.5", 1, 1, WB, 1),
    ("internet_users", "Society", "Internet users", "% of people", 0, 0, WB, 1),
    ("urban_share", "Society", "People in cities", "% of people", 0, 0, WB, 1),
    ("female_labour", "Society", "Women in work or looking", "% of women", 0, 0, WB, 1),
    ("share_65_plus", "Society", "Aged 65 or over", "% of people", 0, 0, WB, 1),
]
# where a reader can see a source whose download link is a large file or a service address
PAGES = {"worldbank.org": "https://data.worldbank.org", "wid.world": "https://wid.world", "bis.org": "https://data.bis.org/topics/TOTAL_CREDIT",
         "oecd.org": "https://data-explorer.oecd.org", "ghoapi": "https://www.who.int/data/gho", "web.archive.org": "https://worldhappiness.report",
         "population.un.org": "https://population.un.org/wpp/"}
OUTCOMES = ["life_satisfaction", "social_support", "negative_affect", "log_suicide", "trust"]
STRAINS = ["unemployment", "log_house_price", "household_debt", "gini", "wealth_top10"]


# What a reader must know about one country's numbers. Shown on its page, and `short` on its arrow.
NOTES = {
    "PSE": {
        "title": "Since October 2023",
        "short": "The surveys ended before the war of October 2023.",
        "text": "The last feelings survey that included Gaza ended the week before 7 October 2023. Gallup could not survey Gaza in 2024 or 2025. Most charts below do not show the war.",
        "source": ["Gallup", "https://news.gallup.com/poll/695645/west-bank-east-jerusalem-palestinian-life-charts.aspx"],
        "facts": [
            ["Life expectancy in Gaza", "40.5 years", "October 2023 to September 2024. It was 75.5 before the war. The study's low and high cases give 44.4 and 36.1.", "The Lancet", "https://doi.org/10.1016/S0140-6736(24)02810-1"],
            ["Unemployment", "79.7% in Gaza", "34.9% in the West Bank. October 2023 to September 2024.", "International Labour Organization", "https://www.ilo.org/resource/news/year-war-unemployment-surges-nearly-80-cent-and-gdp-contracts-almost-85"],
            ["Size of the economy", "−84.7% in Gaza", "−21.7% in the West Bank. In the first year of the war.", "International Labour Organization", "https://www.ilo.org/resource/news/year-war-unemployment-surges-nearly-80-cent-and-gdp-contracts-almost-85"],
        ],
    },
}


def clean(v, digits=4):
    return None if v is None or pd.isna(v) else float(f"{float(v):.{digits}g}")


def pick(row, *names):
    return {n: clean(row[n]) for n in names}


def story(d, info):
    t = {n: pd.read_csv(ROOT / "results" / f"{n}.csv") for n in ("main", "shared_trend", "groups", "strain", "paradox", "fig2_series", "group_members")}
    c = analyse.changes(d, "negative_affect").rename(columns={"from": "since"})
    asked = d.dropna(subset=["negative_affect", "log_gdp"]).groupby("code").year.agg(["min", "max"])
    moves = [{"c": r.code, "n": info.country[r.code], "i": r.income_group,
              "x0": clean(np.exp(r.start_income)), "x1": clean(np.exp(r.start_income + r.dx)),
              "y0": clean(r.start), "y1": clean(r.start + r.dy), "from": int(asked["min"][r.code]), "to": int(asked["max"][r.code]),
              **({"note": NOTES[r.code]["short"]} if r.code in NOTES else {})}
             for r in c.itertuples()]
    grew = t["paradox"].set_index("outcome").loc["negative_affect"]
    assert len(moves) == grew.countries and sum(m["x1"] > m["x0"] and m["y1"] > m["y0"] for m in moves) == grew.grew_and_worse

    effects = {o: {test: {**pick(r, "effect", "low", "high", "q"), "countries": int(r.countries)}
                   for test in ("within", "between")
                   for r in [t["main"][(t["main"].outcome == o) & (t["main"].test == test)].iloc[0]]} for o in OUTCOMES}
    trend = {o: {s: {**pick(r, "effect", "low", "high"), "countries": int(r.countries)}
                 for s in ("all", "high income", "other")
                 for r in [t["shared_trend"][(t["shared_trend"].outcome == o) & (t["shared_trend"]["sample"] == s)].iloc[0]]}
             for o in ("negative_affect", "social_support")}
    lines = {o: {g: {"countries": int(s.countries.iloc[0]), "first": int(s.year.min()), "values": [clean(v) for v in s.sort_values("year")["mean"]]}
                 for g, s in x.groupby("group")} for o, x in t["fig2_series"].groupby("outcome")}
    moved = {m["c"] for m in moves}
    members = t["group_members"][t["group_members"].code.isin(moved)].groupby("group").code.apply(sorted)
    groups = [{"name": r["group"], "countries": int(r.countries), **pick(r, "change_per_decade", "low", "high", "start_level")}
              for _, r in t["groups"][t["groups"].outcome == "negative_affect"].iterrows()]
    assert all(g["countries"] == len(members[g["name"]]) for g in groups)
    strain = {s: {o: pick(t["strain"][(t["strain"].strain == s) & (t["strain"].outcome == o)].iloc[0], "effect", "low", "high", "q", "one_move")
                  for o in OUTCOMES} for s in STRAINS}
    sources = pd.read_csv(ROOT / "data" / "SOURCES.csv")
    return {"moves": moves, "counts": {k: int(grew[k]) for k in ("countries", "grew", "grew_and_worse", "shrank", "shrank_and_worse")},
            "effects": effects, "trend": trend, "lines": lines, "groups": groups, "members": members.to_dict(),
            "strain": strain,
            "sources": [{"name": p, "url": next((page for part, page in PAGES.items() if part in u), u.split(".csv")[0])} for p, u in sources.drop_duplicates("publisher")[["publisher", "url"]].itertuples(index=False)],
            "panel": {"rows": len(d), "countries": int(d.code.nunique()), "first": int(d.year.min()), "last": int(d.year.max())}}


def series(d, info):
    d = d[d.year >= FIRST]
    data = {}
    for key, *_, times in MEASURES:
        data[key] = {}
        for code, s in d.dropna(subset=[key]).sort_values("year").groupby("code"):
            values = (s.set_index("year")[key] * times).reindex(range(s.year.min(), s.year.max() + 1))
            data[key][code] = [int(s.year.min()), *[clean(v, 3 if v and abs(v) < 1000 else 4) for v in values]]
    return {"first": FIRST, "last": int(d.year.max()),
            "countries": {c: {"n": r.country, "r": r.region, "i": r.income_group, **({"note": {k: v for k, v in NOTES[c].items() if k != "short"}} if c in NOTES else {})} for c, r in info.sort_values("country").iterrows()},
            "measures": [{"key": k, "topic": t, "name": n, "unit": u, "digits": g, "good": b, "source": s} for k, t, n, u, g, b, s, _ in MEASURES],
            "data": data}


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    d = analyse.load()
    d["country"] = d.country.replace(SHORT)
    # the World Bank also counts Afghanistan and Pakistan in this region
    d["region"] = d.region.replace("Middle East & North Africa", "Middle East, North Africa, Afghanistan & Pakistan")
    info = d.drop_duplicates("code").set_index("code")[["country", "region", "income_group"]]
    for name, content in (("story", story(d, info)), ("series", series(d, info)), ("charts", charts(d, info))):
        text = json.dumps(content, separators=(",", ":"), allow_nan=False, ensure_ascii=False)
        (out / f"{name}.json").write_text(text)
        print(name, len(text) // 1000, "kB")
    shutil.copy(ROOT / "data" / "panel.csv", out / "panel.csv")
    shutil.copy(ROOT / "paper" / "paper.pdf", out / "paper.pdf")
