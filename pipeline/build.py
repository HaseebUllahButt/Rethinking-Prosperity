"""Merge the raw files into one table with one row per country and year.

    python pipeline/build.py

Nothing is filled in. A missing value stays missing.
"""
import json
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
OUT = ROOT / "data" / "panel.csv"
YEARS = range(1960, 2025)

# Lowest and highest believable value. A number outside stops the build.
LIMITS = {
    "gdp_pc_ppp": (200, 250_000), "gdp_pc_maddison": (200, 200_000), "gdp_pc_usd": (50, 300_000),
    "suicide": (0, 150), "suicide_registered": (0, 100),
    "life_satisfaction": (0, 10), "social_support": (0, 1), "negative_affect": (0, 1), "positive_affect": (0, 1),
    "trust": (0, 100), "happy": (0, 100), "one_person_households": (0, 70),
    "marriage_rate": (0, 25), "divorce_rate": (0, 12), "working_hours": (1000, 3600),
    "household_debt": (0, 200), "house_price_to_income": (10, 500),
    "wealth_top10": (0, 1.5), "wealth_top1": (0, 1.2), "income_top10": (0, 1), "income_top1": (0, 1),
    "fertility": (0.4, 9.5), "life_expectancy": (10, 90), "urban_share": (0, 100), "unemployment": (0, 60),
    "gini": (15, 75), "education_spend": (0.1, 25), "public_health_spend": (0, 30), "median_age": (10, 65),
}

# World Happiness Report names that differ from the World Bank's
WHR_NAMES = {
    "Bolivia": "BOL", "Congo (Brazzaville)": "COG", "Congo (Kinshasa)": "COD", "Czechia": "CZE", "Egypt": "EGY",
    "Gambia": "GMB", "Hong Kong S.A.R. of China": "HKG", "Iran": "IRN", "Ivory Coast": "CIV", "Kosovo": "XKX",
    "Kyrgyzstan": "KGZ", "Laos": "LAO", "Moldova": "MDA", "Russia": "RUS", "Slovakia": "SVK", "Somalia": "SOM",
    "South Korea": "KOR", "State of Palestine": "PSE", "Syria": "SYR", "Taiwan Province of China": "TWN",
    "Tanzania": "TZA", "Türkiye": "TUR", "Turkiye": "TUR", "Turkey": "TUR", "Venezuela": "VEN", "Vietnam": "VNM",
    "Yemen": "YEM", "Eswatini": "SWZ", "North Macedonia": "MKD", "Cuba": "CUB", "Bahamas": "BHS", "Belize": "BLZ",
    "Puerto Rico": "PRI", "United States": "USA", "United Kingdom": "GBR",
}


def owid(name, column):
    d = pd.read_csv(RAW / f"{name}.csv")
    return d.rename(columns={d.columns[3]: column})[["code", "year", column]].dropna()


def who_estimates():
    d = pd.DataFrame(json.loads((RAW / "who_ghe_suicide.json").read_text())["value"])
    d = d[(d.SpatialDimType == "COUNTRY") & (d.Dim1 == "SEX_BTSX")]
    return d.rename(columns={"SpatialDim": "code", "TimeDim": "year", "NumericValue": "suicide",
                             "Low": "suicide_low", "High": "suicide_high"})[
        ["code", "year", "suicide", "suicide_low", "suicide_high"]]


def corruption():
    rows = json.loads((RAW / "wgi_corruption.json").read_text())[1]
    return pd.DataFrame([(r["countryiso3code"], int(r["date"]), r["value"]) for r in rows if r["value"] is not None and r["countryiso3code"]],
                        columns=["code", "year", "corruption_control"])


def happiness(countries):
    d = pd.read_excel(RAW / "whr_panel_2005_2023.xls")
    d["code"] = d["Country name"].map({**dict(zip(countries.country, countries.code)), **WHR_NAMES})
    lost = sorted(d.loc[d.code.isna(), "Country name"].unique())
    if set(lost) - {"Somaliland region"}:
        raise SystemExit(f"Happiness report countries without a code: {lost}")
    return d.rename(columns={"Life Ladder": "life_satisfaction", "Social support": "social_support",
                             "Negative affect": "negative_affect", "Positive affect": "positive_affect"})[
        ["code", "year", "life_satisfaction", "social_support", "negative_affect", "positive_affect"]].dropna(subset=["code"])


def household_debt(iso2):
    with zipfile.ZipFile(RAW / "WS_TC_csv_flat.zip") as z, z.open(z.namelist()[0]) as f:
        d = pd.read_csv(f, low_memory=False)
    d.columns = [c.split(":")[0] for c in d.columns]
    keep = (d.TC_BORROWERS.str.startswith("H:") & d.TC_LENDERS.str.startswith("A:") & d.VALUATION.str.startswith("M:")
            & d.UNIT_TYPE.str.startswith("770:") & d.TC_ADJUST.str.startswith("A:") & d.FREQ.str.startswith("Q:"))
    d = d[keep].dropna(subset=["OBS_VALUE"])
    d["code"] = d.BORROWERS_CTY.str[:2].map(iso2)
    d["year"] = d.TIME_PERIOD.astype(str).str[:4].astype(int)
    return d.dropna(subset=["code"]).groupby(["code", "year"]).OBS_VALUE.mean().rename("household_debt").reset_index()


def house_prices():
    d = pd.read_csv(RAW / "oecd_house_prices.csv", low_memory=False)
    d = d[(d.FREQ == "A") & (d.MEASURE == "HPI_YDH")]
    return pd.DataFrame({"code": d.REF_AREA, "year": d.TIME_PERIOD.astype(int), "house_price_to_income": d.OBS_VALUE})


def population_facts():
    # keep_default_na: Namibia's two-letter code is "NA", which pandas would read as missing
    d = pd.read_csv(RAW / "WPP2024_Demographic_Indicators_Medium.csv.gz", low_memory=False,
                    usecols=["ISO3_code", "ISO2_code", "Time", "MedianAgePop"], keep_default_na=False, na_values=[""])
    d = d[d.ISO3_code.notna()]
    iso2 = d.drop_duplicates("ISO2_code").set_index("ISO2_code").ISO3_code.to_dict()
    # 2024 onwards is a projection, not a record
    d = d[d.Time <= 2023]
    return iso2, pd.DataFrame({"code": d.ISO3_code, "year": d.Time, "median_age": d.MedianAgePop})


def build():
    countries = pd.read_csv(RAW / "wdi_countries.csv")
    iso2, ages = population_facts()
    wdi = pd.read_csv(RAW / "wdi_selected.csv").pivot(index=["code", "year"], columns="indicator", values="value").reset_index()
    wid = pd.read_csv(RAW / "wid_selected.csv", keep_default_na=False, na_values=[""])
    wid["code"] = wid.iso2.map(iso2)
    wid = wid.dropna(subset=["code"]).pivot(index=["code", "year"], columns="indicator", values="value").reset_index()

    panel = pd.MultiIndex.from_product([countries.code, YEARS], names=["code", "year"]).to_frame(index=False)
    tables = [wdi, wid, ages, who_estimates(), corruption(), happiness(countries), household_debt(iso2), house_prices(),
              owid("maddison_gdp", "gdp_pc_maddison"), owid("who_mdb_suicide", "suicide_registered"),
              owid("wvs_trust", "trust"), owid("wvs_happy", "happy"),
              owid("one_person_households", "one_person_households"), owid("marriage_rate", "marriage_rate"),
              owid("divorce_rate", "divorce_rate"), owid("working_hours", "working_hours")]
    for t in tables:
        if t.duplicated(["code", "year"]).any():
            raise SystemExit(f"Repeated country-years in table with {list(t.columns)}")
        panel = panel.merge(t, on=["code", "year"], how="left", validate="one_to_one")
    panel = panel.merge(countries, on="code", validate="many_to_one")
    values = [c for c in panel.columns if c not in ("code", "year", "country", "region", "income_group")]
    panel = panel.dropna(subset=values, how="all")
    return panel[["code", "country", "region", "income_group", "year", *values]].sort_values(["code", "year"])


# Columns whose publisher is known to hold a few impossible entries. These are removed and logged.
KNOWN_BAD = ["education_spend"]


def remove_known_bad(panel):
    log = []
    for column in KNOWN_BAD:
        low, high = LIMITS[column]
        wrong = panel[column].notna() & ~panel[column].between(low, high)
        log.append(panel.loc[wrong, ["code", "country", "year"]].assign(column=column, removed_value=panel.loc[wrong, column]))
        panel.loc[wrong, column] = float("nan")
    pd.concat(log).to_csv(ROOT / "data" / "REMOVED.csv", index=False)


def check(panel):
    bad = []
    for column, (low, high) in LIMITS.items():
        out = panel[(panel[column] < low) | (panel[column] > high)]
        bad += [f"{column}: {r.code} {r.year} = {getattr(r, column)}" for r in out.itertuples()]
    return bad


if __name__ == "__main__":
    table = build()
    remove_known_bad(table)
    problems = check(table)
    table.to_csv(OUT, index=False)
    cover = table.melt(["code", "year"], [c for c in table.columns[5:]]).dropna().groupby("variable").agg(
        countries=("code", "nunique"), rows=("code", "size"), first=("year", "min"), last=("year", "max"))
    cover.to_csv(ROOT / "data" / "COVERAGE.csv")
    print(cover.to_string())
    print(f"{len(table)} rows, {table.code.nunique()} countries")
    if problems:
        raise SystemExit("Values outside believable limits:\n" + "\n".join(problems[:40]))
