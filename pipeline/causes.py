"""Run every test in paper/ANALYSIS_PLAN_2.md: conflict and food prices.

    python pipeline/causes.py

Results go to results/causes_*.csv. Effects are for one standard deviation of the within-country values.
"""
import json

import numpy as np
import pandas as pd

from analyse import RESULTS, adjust, load, usable, within, within_two_way

OUTCOMES = ["negative_affect", "log_suicide", "life_satisfaction", "social_support", "trust"]
MEASURES = ["conflict", "food_rise"]
POOR = ["Low income", "Lower middle income"]


def prepare(d):
    d = d.sort_values(["code", "year"]).copy()
    d["decade"] = (d.year - 2010) / 10
    people = d.population / 100_000
    d["conflict"] = np.log1p(d.conflict_deaths / people)
    d["conflict_low"] = np.log1p(d.conflict_deaths_low / people)
    d["conflict_high"] = np.log1p(d.conflict_deaths_high / people)
    d["conflict_battle"] = np.log1p(d.battle_deaths / people)
    d["conflict_25"] = (d.conflict_deaths >= 25).astype(float).where(d.conflict_deaths.notna())
    d["log_food"] = 100 * np.log(d.food_prices)
    d["food_rise"] = neighbour(d, "log_food", -1, minus=True)
    d["food_rise_capped"] = d.food_rise.clip(-50, 50)
    d["food_relative"] = d.log_food - 100 * np.log(d.consumer_prices)
    # Israel is already missing, because the source counts Gaza and the West Bank under it
    d.loc[d.code == "PSE", [c for c in d if c.startswith("conflict") or c == "battle_deaths"]] = np.nan
    for m in MEASURES:
        d[f"{m}_last"], d[f"{m}_next"] = neighbour(d, m, -1), neighbour(d, m, 1)
    return d


def neighbour(d, column, step, minus=False):
    """The value one calendar year before (-1) or after (1) in the same country. Missing if that year is missing."""
    look = d.set_index(["code", "year"])[column]
    near = look.reindex(pd.MultiIndex.from_arrays([d.code, d.year + step])).to_numpy()
    return d[column].to_numpy() - near if minus else near


def spread(d, y, xs, m):
    """One standard deviation of the within-country values, in the rows the model uses."""
    s = usable(d, y, ["log_gdp", *xs])
    return float(s[m].sub(s.groupby("code")[m].transform("mean")).std())


def effect(d, y, m, extra=(), sd=None):
    xs = [m, *extra]
    sd = sd or spread(d, y, xs, m)
    r = within(d.assign(z=d[m] / sd), y, ["log_gdp", "z", *extra])["z"]
    return {"one_move": sd, **r}


def by_region(d):
    """Countries are compared only with others in the same region and year."""
    return d.assign(year=pd.factorize(d.region + d.year.astype(str))[0])


def links(d):
    out = adjust([{"outcome": y, "measure": m, **effect(d, y, m)} for y in OUTCOMES for m in MEASURES])
    for r in out:
        hard = effect(by_region(d), r["outcome"], r["measure"])
        r |= {f"region_{k}": hard[k] for k in ("effect", "low", "high", "p")}
        same = hard["low"] > 0 if r["effect"] > 0 else hard["high"] < 0
        r["clear"] = bool(r["q"] < 0.05 and same)  # the rule set in the plan
    return out


def together(d):
    out = []
    for y in OUTCOMES:
        for m in MEASURES:
            other = [x for x in MEASURES if x != m]
            out.append({"outcome": y, "measure": m, **effect(d, y, m, other)})
    return out


def checks(d, y="negative_affect"):
    out = []

    def add(measure, name, r, **more):
        out.append({"outcome": y, "measure": measure, "check": name, **r, **more})

    for m in MEASURES:
        add(m, "main", effect(d, y, m))
        add(m, "region by year effects", effect(by_region(d), y, m))
        add(m, "before 2020", effect(d[d.year < 2020], y, m))
        add(m, "last year's value, this year held fixed", effect(d, y, f"{m}_last", [m]))
        add(m, "this year's value, last year held fixed", effect(d, y, m, [f"{m}_last"]))
        add(m, "false test: next year's value, this year held fixed", effect(d, y, f"{m}_next", [m]))
        s = usable(d, y, ["log_gdp", m])
        sd = spread(d, y, [m], m)
        each = {c: effect(s[s.code != c], y, m, sd=sd)["effect"] for c in s.code.unique()}
        low, high = min(each, key=each.get), max(each, key=each.get)
        add(m, "leave one country out", {"effect": float(np.median(list(each.values()))), "low": each[low], "high": each[high], "p": None,
                                         "rows": len(s), "countries": len(each)}, note=f"lowest without {low}, highest without {high}")
    for m, name in (("conflict_low", "low estimate of deaths"), ("conflict_high", "high estimate of deaths"), ("conflict_battle", "state conflict only")):
        add("conflict", name, effect(d, y, m))
    add("conflict", "25 deaths or more, yes or no", effect(d, y, "conflict_25", sd=1.0))
    add("food_rise", "capped at 50", effect(d, y, "food_rise_capped"))
    add("food_rise", "food prices relative to all prices", effect(d, y, "food_relative"))
    return out


def centred(s, y, xs):
    """The outcome and the measures with each country's average removed."""
    codes = pd.factorize(s.code)[0]
    m = s[[y, *xs]].to_numpy(float)
    size = np.bincount(codes)
    m = m - np.stack([np.bincount(codes, v) / size for v in m.T], axis=1)[codes]
    return m


def explained(d, y="negative_affect", draws=1000, seed=1):
    """How much smaller is the rise at the same income once each measure is held fixed? Same rows, countries resampled whole."""
    out = []
    samples = {"all": d, "low and lower middle income": d[d.income_group.isin(POOR)], "Sub-Saharan Africa": d[d.region == "Sub-Saharan Africa"]}
    for sample, part in samples.items():
        for name, ms in (("conflict", ["conflict"]), ("food_rise", ["food_rise"]), ("both", MEASURES)):
            s = usable(part, y, ["log_gdp", *ms, "decade"]).sort_values("code")
            before = within_two_way(s, y, ["log_gdp", "decade"])["decade"]
            after = within_two_way(s, y, ["log_gdp", *ms, "decade"])["decade"]
            m = centred(s, y, ["log_gdp", *ms, "decade"])
            # sums of products for each country, so a resample only adds them up
            parts = np.stack([m[i].T @ m[i] for i in pd.Series(range(len(s))).groupby(s.code.to_numpy()).apply(lambda v: v.to_numpy())])
            short = [1, m.shape[1] - 1]
            full = list(range(1, m.shape[1]))
            rng, gaps = np.random.default_rng(seed), []
            for _ in range(draws):
                t = parts[rng.integers(0, len(parts), len(parts))].sum(axis=0)
                gaps.append(np.linalg.solve(t[np.ix_(short, short)], t[short, 0])[-1] - np.linalg.solve(t[np.ix_(full, full)], t[full, 0])[-1])
            low, high = np.percentile(gaps, [2.5, 97.5])
            out.append({"sample": sample, "held_fixed": name, "rise_before": before["effect"], "before_low": before["low"], "before_high": before["high"],
                        "rise_after": after["effect"], "after_low": after["low"], "after_high": after["high"],
                        "explained": before["effect"] - after["effect"], "low": float(low), "high": float(high),
                        "share": (before["effect"] - after["effect"]) / before["effect"], "rows": before["rows"], "countries": before["countries"]})
    return out


def coverage(d):
    """How often is a country surveyed in years with and without heavy conflict?"""
    s = d[d.year.between(2006, 2023)].dropna(subset=["conflict"])
    s = s.assign(heavy=np.expm1(s.conflict) > 10)
    ever = s.groupby("code").negative_affect.transform("count") > 0
    out = []
    for name, part in (("all", s), ("surveyed at least once", s[ever])):
        g = part.groupby("heavy").agg(country_years=("code", "size"), surveyed=("negative_affect", "count"), countries=("code", "nunique")).reset_index()
        out += g.assign(share=g.surveyed / g.country_years, group=name).to_dict("records")
    return out


def added_later(d):
    """Not in the plan. Added after an independent check, to see if the two strongest links hold."""
    y, m = "life_satisfaction", "food_rise"
    s = usable(d, y, ["log_gdp", m])
    extreme = sorted(s[s[m] > 50].code.unique())
    return [
        {"outcome": y, "measure": m, "check": "false test: next year's value, this year held fixed", **effect(d, y, f"{m}_next", [m])},
        {"outcome": y, "measure": m, "check": "without countries that had a rise above 50", **effect(d[~d.code.isin(extreme)], y, m), "note": " ".join(extreme)},
        {"outcome": y, "measure": m, "check": "capped at 50", **effect(d, y, "food_rise_capped")},
        {"outcome": "negative_affect", "measure": "conflict", "check": "without Syria", **effect(d[d.code != "SYR"], "negative_affect", "conflict")},
    ]


def main():
    d = prepare(load())
    found = {"links": links, "together": together, "checks": checks, "explained": explained, "coverage": coverage, "added_later": added_later}
    results = {k: f(d) for k, f in found.items()}
    pd.set_option("display.width", 240, "display.max_columns", 30, "display.max_rows", 200, "display.float_format", "{:.3f}".format)
    for k, r in results.items():
        pd.DataFrame(r).to_csv(RESULTS / f"causes_{k}.csv", index=False)
        print(f"\n== {k}\n{pd.DataFrame(r).to_string(index=False)}")
    (RESULTS / "causes.json").write_text(json.dumps(results, indent=1, default=float))


if __name__ == "__main__":
    main()
