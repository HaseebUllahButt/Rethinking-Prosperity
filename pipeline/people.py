"""Run every test in paper/ANALYSIS_PLAN_3.md: the same people, one year later.

    python pipeline/people.py

Uses the Global Flourishing Study, waves 1 and 2. Only country results are saved, never a person's answers.
"""
import json

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

from analyse import RESULTS, ROOT, adjust

FILE = ROOT / "data" / "raw" / "gfs_all_countries_wave2.csv"
COUNTRIES = {1: "ARG", 2: "AUS", 3: "BRA", 4: "EGY", 5: "DEU", 6: "IND", 7: "IDN", 8: "ISR", 9: "JPN", 10: "KEN", 11: "MEX", 12: "NGA", 13: "PHL",
             14: "POL", 16: "ZAF", 17: "ESP", 18: "TZA", 19: "TUR", 20: "GBR", 22: "USA", 23: "SWE", 24: "HKG", 25: "CHN"}
ITEMS = ["INTEREST", "DEPRESSED", "FEEL_ANXIOUS", "CONTROL_WORRY"]
TESTS = ["money_worse", "money_better", "job_lost", "job_found", "support_fell"]
NOT_PROBABILITY = ["CHN", "HKG", "JPN", "SWE"]
LATE_ANSWERS = ["DEU", "ESP", "GBR"]  # Gallup reports that some late answers here do not match the first round
NEW_BRACKETS = ["ARG", "TUR", "EGY"]
LEAST = 30


def load():
    twice = [*ITEMS, "INCOME_FEELINGS", "INCOME", "EMPLOYMENT", "PEOPLE_HELP", "HEALTH_PROB", "MARITAL_STATUS", "TRUST_PEOPLE"]
    use = ["COUNTRY", "WAVE_Y2", "AGE_Y1", "GENDER", "EDUCATION_3_Y1", "PSU", "ANNUAL_WEIGHT_C1", "ANNUAL_WEIGHT_L2", *(f"{c}_Y{w}" for c in twice for w in (1, 2))]
    raw = pd.read_csv(FILE, usecols=use, low_memory=False).apply(pd.to_numeric, errors="coerce")
    d = pd.DataFrame({"code": raw.COUNTRY.map(COUNTRIES), "both": raw.WAVE_Y2 == 2, "psu": raw.PSU, "w1": raw.ANNUAL_WEIGHT_C1, "w": raw.ANNUAL_WEIGHT_L2})
    d["age"] = pd.cut(raw.AGE_Y1, [17, 29, 44, 59, 120], labels=False)
    d["gender"] = raw.GENDER.map({1: 0, 2: 1, 3: 2, 4: 2})
    d["education"] = raw.EDUCATION_3_Y1.where(raw.EDUCATION_3_Y1.between(1, 3))
    for w in (1, 2):
        items = [4 - raw[f"{c}_Y{w}"].where(raw[f"{c}_Y{w}"].between(1, 4)) for c in ITEMS]  # 0 not at all, 3 nearly every day
        d[f"low{w}"], d[f"anxious{w}"] = items[0] + items[1], items[2] + items[3]
        d[f"distress{w}"] = d[f"low{w}"] + d[f"anxious{w}"]
        d[f"high{w}"] = (100.0 * (d[f"distress{w}"] >= 6)).where(d[f"distress{w}"].notna())
        d[f"hard{w}"] = raw[f"INCOME_FEELINGS_Y{w}"].map({1: 0, 2: 0, 3: 1, 4: 1})
        d[f"work{w}"] = raw[f"EMPLOYMENT_Y{w}"].map({1: "job", 2: "job", 6: "none", **{k: "other" for k in (3, 4, 5, 7, 8)}})
        d[f"support{w}"] = raw[f"PEOPLE_HELP_Y{w}"].where(raw[f"PEOPLE_HELP_Y{w}"].between(0, 10))
        d[f"trust{w}"] = 5 - raw[f"TRUST_PEOPLE_Y{w}"].where(raw[f"TRUST_PEOPLE_Y{w}"].between(1, 5))  # 0 none, 4 all people can be trusted
        d[f"sick{w}"] = raw[f"HEALTH_PROB_Y{w}"].map({1: 1, 2: 0})
        d[f"partner{w}"] = raw[f"MARITAL_STATUS_Y{w}"].map({2: 1, 6: 1, 1: 0, 3: 0, 4: 0, 5: 0})
        # brackets are numbered from low to high after the country number; 98 and 99 are "does not know" and "refused"
        inside = (raw[f"INCOME_Y{w}"] // 100 == raw.COUNTRY) & (raw[f"INCOME_Y{w}"] % 100).between(1, 89)
        d[f"bracket{w}"] = (raw[f"INCOME_Y{w}"] % 100).where(inside)
    d["support_fell"] = (d.support1 - d.support2) / 3
    return d


def dummies(s, columns):
    return [pd.get_dummies(s[c], prefix=c, drop_first=True, dtype=float) for c in columns]


def regress(y, x, w, group):
    """Weighted least squares with errors grouped by sampling unit. Returns the estimates and their covariance."""
    x = sm.add_constant(x).to_numpy(float)
    keep = np.r_[True, x[:, 1:].std(axis=0) > 0]
    r = np.sqrt(w)[:, None]
    xx = np.linalg.pinv((x[:, keep] * r).T @ (x[:, keep] * r))
    b = xx @ (x[:, keep] * w[:, None]).T @ y
    scores = x[:, keep] * (w * (y - x[:, keep] @ b))[:, None]
    g = pd.factorize(group)[0]
    sums = np.stack([np.bincount(g, v) for v in scores.T], axis=1)
    n, k, m = len(y), keep.sum(), g.max() + 1
    cover = m / (m - 1) * (n - 1) / (n - k) * xx @ sums.T @ sums @ xx
    full_b, full_v = np.zeros(len(keep)), np.zeros((len(keep), len(keep)))
    full_b[keep], full_v[np.ix_(keep, keep)] = b, cover
    return full_b, full_v


def sample(d, test):
    """The people in one test, with x = 1 for those whose life changed."""
    if test == "support_fell":
        return d.assign(x=d.support_fell)
    start, end, column = {"money_worse": (0, 1, "hard"), "money_better": (1, 0, "hard"), "job_lost": ("job", "none", "work"), "job_found": ("none", "job", "work")}[test]
    s = d[(d[f"{column}1"] == start) & d[f"{column}2"].isin([start, end])]
    return s.assign(x=(s[f"{column}2"] == end).astype(float))


def enough(s, test):
    return len(s) > 2 * LEAST if test == "support_fell" else min((s.x == 1).sum(), (s.x == 0).sum()) >= LEAST


def by_country(d, test, outcome="distress", weight="w", extra=()):
    rows = []
    s = sample(d[d.both], test)
    s = s.assign(y=s[f"{outcome}2"] - s[f"{outcome}1"]).dropna(subset=["x", "y", "age", "gender", "education", weight, *extra])
    for code, c in s.groupby("code"):
        if not enough(c, test):
            continue
        x = pd.concat([c[["x", *extra]], *dummies(c, ["age", "gender", "education"])], axis=1)
        b, v = regress(c.y.to_numpy(float), x, c[weight].to_numpy(float), c.psu)
        rows.append({"code": code, "effect": b[1], "se": np.sqrt(v[1, 1]), "people": len(c), "changed": int((c.x != 0).sum())})
    return pd.DataFrame(rows)


def joint(d):
    """All changes in one model. Each result is compared with the same group as in the main tests."""
    s = d[d.both].copy()
    s["y"] = s.distress2 - s.distress1
    for c in ("hard", "sick", "partner"):
        s[c] = s[f"{c}1"].map({0: "a", 1: "b"}) + s[f"{c}2"].map({0: "a", 1: "b"})
    s["work"] = s.work1 + "-" + s.work2
    s.loc[s.work.notna() & ~s.work.isin(["job-job", "job-none", "none-none", "none-job"]), "work"] = "rest"
    s = s.dropna(subset=["y", "hard", "sick", "partner", "work", "support_fell", "age", "gender", "education", "w"])
    out = {t: [] for t in TESTS}
    pairs = {"money_worse": ("hard_ab", "hard_aa"), "money_better": ("hard_ba", "hard_bb"), "job_lost": ("work_job-none", "work_job-job"), "job_found": ("work_none-job", "work_none-none")}
    for code, c in s.groupby("code"):
        x = pd.concat([c[["support_fell"]], *dummies(c, ["hard", "work", "sick", "partner", "age", "gender", "education"])], axis=1)
        b, v = regress(c.y.to_numpy(float), x, c.w.to_numpy(float), c.psu)
        names = ["const", *x.columns]
        for test in TESTS:
            if not enough(sample(c, test), test):
                continue
            pick = np.zeros(len(names))
            for name, sign in zip(pairs.get(test, ("support_fell",)), (1, -1)):
                if name in names:  # a missing name is the base group, which is zero
                    pick[names.index(name)] = sign
            out[test].append({"code": code, "effect": pick @ b, "se": np.sqrt(pick @ v @ pick), "people": len(c)})
    return {t: pd.DataFrame(r) for t, r in out.items()}


def combine(t):
    """Random effects (DerSimonian and Laird), with the Hartung and Knapp range."""
    y, v = t.effect.to_numpy(), t.se.to_numpy() ** 2
    k = len(y)
    w = 1 / v
    q = np.sum(w * (y - np.sum(w * y) / w.sum()) ** 2)
    tau2 = max(0.0, (q - (k - 1)) / (w.sum() - np.sum(w**2) / w.sum()))
    w = 1 / (v + tau2)
    mean = np.sum(w * y) / w.sum()
    se = np.sqrt(np.sum(w * (y - mean) ** 2) / (k - 1) / w.sum())
    crit, wide = stats.t.ppf(0.975, k - 1), stats.t.ppf(0.975, k - 2) * np.sqrt(tau2 + se**2)
    return {"effect": mean, "low": mean - crit * se, "high": mean + crit * se, "p": float(2 * stats.t.sf(abs(mean / se), k - 1)),
            "new_country_low": mean - wide, "new_country_high": mean + wide, "countries": k, "countries_above_zero": int((y > 0).sum()),
            "people": int(t.people.sum()), **({"changed": int(t.changed.sum())} if "changed" in t else {})}


def slope(t, z):
    """Random-effects regression of the country results on z."""
    y, v, x = t.effect.to_numpy(), t.se.to_numpy() ** 2, np.column_stack([np.ones(len(t)), z])
    w = np.diag(1 / v)
    p = w - w @ x @ np.linalg.inv(x.T @ w @ x) @ x.T @ w
    k = len(y)
    tau2 = max(0.0, (y @ p @ y - (k - 2)) / np.trace(p))
    w = np.diag(1 / (v + tau2))
    cover = np.linalg.inv(x.T @ w @ x)
    b = cover @ x.T @ w @ y
    r = y - x @ b
    se = np.sqrt(cover[1, 1] * (r @ w @ r) / (k - 2))
    crit = stats.t.ppf(0.975, k - 2)
    return {"effect": b[1], "low": b[1] - crit * se, "high": b[1] + crit * se, "p": float(2 * stats.t.sf(abs(b[1] / se), k - 2)), "countries": k}


def spread(d):
    """The usual distance between people: one standard deviation of distress in wave 1, inside a country."""
    s = d[d.both].dropna(subset=["distress1", "w"])
    m = s.groupby("code").apply(lambda c: np.sqrt(np.average((c.distress1 - np.average(c.distress1, weights=c.w)) ** 2, weights=c.w)))
    return float(m.mean())


def dropout_weights(d):
    """Wave 1 weight divided by the chance of answering wave 2, from the starting answers."""
    need = ["distress1", "hard1", "work1", "support1", "age", "gender", "education", "w1"]
    s = d.dropna(subset=need)
    out = pd.Series(np.nan, index=d.index)
    for _, c in s.groupby("code"):
        x = pd.concat([c[["distress1", "hard1", "support1"]], *dummies(c, ["work1", "age", "gender", "education"])], axis=1)
        x = sm.add_constant(x.loc[:, x.std() > 0])
        chance = sm.GLM(c.both.astype(float), x, family=sm.families.Binomial()).fit().fittedvalues
        w = c.w1 / chance
        out[c.index] = w.clip(upper=w.quantile(0.99))
    return out


def bracket_moves(d, sign):
    """People whose household income bracket moved one way, against people in the same bracket. Set up like a move into difficulty."""
    s = d[~d.code.isin(NEW_BRACKETS)].dropna(subset=["bracket1", "bracket2"])
    s = s[(np.sign(s.bracket2 - s.bracket1) * sign) >= 0]
    return s.assign(hard1=0, hard2=(s.bracket2 != s.bracket1).astype(int))


def repeat_answers(d):
    """How alike are a person's distress scores in the two rounds? Low values mean noisy answers, which hide real links."""
    s = d[d.both].dropna(subset=["distress1", "distress2"])
    return pd.DataFrame([{"code": c, "repeat": g.distress1.corr(g.distress2), "people": len(g)} for c, g in s.groupby("code")])


def added_later(d, runs, sd, log_income):
    """Not in the plan. Added after an independent check that tried to break the results."""
    out = []

    def add(test, name, r, **more):
        out.append({"test": test, "check": name, **combine(r), **more})

    for t in TESTS:
        add(t, "without Germany, Spain and the United Kingdom", runs[t][~runs[t].code.isin(LATE_ANSWERS)])
    usual = d[d.both].groupby("code").trust1.std().mean()
    big = runs["job_lost"]
    add("job_lost", "only countries with at least 100 people in each group", big[(big.changed >= 100) & (big.people - big.changed >= 100)])
    same = d[d.hard1 == d.hard2]
    for name, sign in (("income bracket went down, same money rating", -1), ("income bracket went up, same money rating", 1)):
        add("bracket", name, by_country(bracket_moves(same, sign), "money_worse"))
    add("money_worse", "trust in people as the outcome, share of its usual spread", by_country(d.assign(trust1=d.trust1 / usual, trust2=d.trust2 / usual), "money_worse", outcome="trust"))
    s = sample(d[d.both], "money_worse").assign(distress2=lambda t: t.distress1, distress1=0)
    add("money_worse", "distress in the first round, before the change", by_country(s, "money_worse"))
    r = repeat_answers(d)
    out.append({"test": "repeat", "check": "correlation between income per person and repeat of answers", "effect": float(np.corrcoef(r["repeat"], log_income[r.code])[0, 1]), "countries": len(r)})
    for t in ("money_worse", "money_better", "support_fell"):
        m = runs[t].merge(r[["code", "repeat"]], on="code")
        steady = m[m["repeat"] >= 0.5]
        add(t, "only countries with a repeat of 0.5 or more", steady)
        add(t, "only countries with a repeat below 0.5", m[m["repeat"] < 0.5])
    return out


def main():
    d = load()
    d["w_dropout"], d["one"] = dropout_weights(d), 1.0
    sd = spread(d)
    income = pd.read_csv(ROOT / "data" / "panel.csv").query("year == 2023").set_index("code")
    main_runs = {t: by_country(d, t) for t in TESTS}
    links = adjust([{"test": t, **combine(r)} for t, r in main_runs.items()])
    for r in links:
        r["share_of_spread"] = r["effect"] / sd

    checks = []

    def add(test, name, r, **more):
        checks.append({"test": test, "check": name, **combine(r), **more})

    together = joint(d)
    for t in TESTS:
        add(t, "main", main_runs[t])
        add(t, "starting distress held fixed", by_country(d, t, extra=("distress1",)))
        add(t, "all changes together", together[t])
        add(t, "only countries with some probability sampling", main_runs[t][~main_runs[t].code.isin(NOT_PROBABILITY)])
        add(t, "no weights", by_country(d, t, weight="one"))
        add(t, "corrected for who dropped out", by_country(d, t, weight="w_dropout"))
        each = {c: combine(main_runs[t][main_runs[t].code != c])["effect"] for c in main_runs[t].code}
        low, high = min(each, key=each.get), max(each, key=each.get)
        checks.append({"test": t, "check": "leave one country out", "effect": float(np.median(list(each.values()))), "low": each[low], "high": each[high],
                       "countries": len(each), "note": f"lowest without {low}, highest without {high}"})
        for outcome, name in (("low", "depression questions only"), ("anxious", "anxiety questions only"), ("high", "score of 6 or more, percentage points")):
            add(t, name, by_country(d, t, outcome=outcome))
    for name, sign in (("income bracket went down", -1), ("income bracket went up", 1)):
        add("bracket", name, by_country(bracket_moves(d, sign), "money_worse"))
    for r in links:
        mine = [c for c in checks if c["test"] == r["test"] and c["check"] in ("starting distress held fixed", "all changes together", "only countries with some probability sampling")]
        r["clear"] = bool(r["q"] < 0.05 and len(mine) == 3 and all(c["low"] > 0 if r["effect"] > 0 else c["high"] < 0 for c in mine))

    by_income = adjust([{"test": t, **slope(r, np.log(income.gdp_pc_ppp[r.code].to_numpy()) / np.log(2))} for t, r in main_runs.items()])

    # other direction: does starting distress go with a later move into money difficulty?
    s = d[d.both & (d.hard1 == 0)].dropna(subset=["hard2", "distress1", "age", "gender", "education", "w"])
    rows = []
    for code, c in s.groupby("code"):
        x = pd.concat([c[["distress1"]] / sd, *dummies(c, ["age", "gender", "education"])], axis=1)
        b, v = regress(100 * c.hard2.to_numpy(float), x, c.w.to_numpy(float), c.psu)
        rows.append({"code": code, "effect": b[1], "se": np.sqrt(v[1, 1]), "people": len(c)})
    other_way = [{"test": "starting distress and a later move into money difficulty, percentage points per standard deviation", **combine(pd.DataFrame(rows))}]

    countries = pd.concat([r.assign(test=t, country=r.code.map(income.country), gdp_pc_ppp=r.code.map(income.gdp_pc_ppp)) for t, r in main_runs.items()])
    people = d.groupby("code").agg(wave1=("both", "size"), both=("both", "sum")).reset_index()
    people["distress_wave1"] = [np.average(c.distress1, weights=c.w) for _, c in d[d.both].dropna(subset=["distress1", "distress2", "w"]).groupby("code")]
    people["distress_wave2"] = [np.average(c.distress2, weights=c.w) for _, c in d[d.both].dropna(subset=["distress1", "distress2", "w"]).groupby("code")]
    people["repeat"] = repeat_answers(d)["repeat"]
    later = added_later(d, main_runs, sd, np.log(income.gdp_pc_ppp))
    found = {"links": links, "checks": checks, "added_later": later, "by_income": by_income, "other_way": other_way, "countries": countries.to_dict("records"), "sample": people.to_dict("records"),
             "size": [{"people_wave1": len(d), "people_both": int(d.both.sum()), "countries": d.code.nunique(), "spread": sd}]}
    pd.set_option("display.width", 240, "display.max_columns", 30, "display.max_rows", 300, "display.float_format", "{:.3f}".format)
    for k, r in found.items():
        pd.DataFrame(r).to_csv(RESULTS / f"people_{k}.csv", index=False)
        if k != "countries":
            print(f"\n== {k}\n{pd.DataFrame(r).to_string(index=False)}")
    (RESULTS / "people.json").write_text(json.dumps(found, indent=1, default=float))


if __name__ == "__main__":
    main()
